"""Rules that run inside a save: Dataverse's real-time workflows, written from a script.

A rule can refuse a save, copy one column to another or build a name from parts. It runs as its owner, so it can read
records that the person saving can't. docs/dataverse-notes.md says what it can't do.

    rules.rule(dv, "Workforce - Keep an Adverse Action's Number as Its Name", TABLE, "appbase_name",
               [("NotEqual", "appbase_name", TABLE, "appbase_actionnumber")], rules.copy(TABLE, "appbase_actionnumber", "appbase_name"))
"""
import itertools
import json
import re

import schema

SDK = "Version=9.0.0.0, Culture=neutral, PublicKeyToken=31bf3856ad364e35"
TEXT = '<InArgument x:TypeArguments="s:Type"{}><mxswa:ReferenceLiteral x:TypeArguments="s:Type" Value="x:String" /></InArgument>'


def activity(kind, arguments="", properties="", name=None, key=""):
    return (f'<mxswa:ActivityReference {key}AssemblyQualifiedName="Microsoft.Crm.Workflow.Activities.{kind}, Microsoft.Crm.Workflow, {SDK}" DisplayName="{name or kind}">'
            + (f"<mxswa:ActivityReference.Arguments>{arguments}</mxswa:ActivityReference.Arguments>" if arguments else "")
            + (f"<mxswa:ActivityReference.Properties>{properties}</mxswa:ActivityReference.Properties>" if properties else "") + "</mxswa:ActivityReference>")


def literal(text, variable):
    """Put some text in a variable. Importing a solution rewrites every rule, and cuts plain text at a comma, so anything
    but letters, digits and a few safe marks is written as its character code, which comes through whole."""
    coded = "".join(c if c.isascii() and (c.isalnum() or c in " .-:/") else f"&amp;#{ord(c)};" for c in text)
    return evaluate("CreateCrmType", f"Microsoft.Xrm.Sdk.Workflow.WorkflowPropertyType.String, &quot;{coded}&quot;, &quot;String&quot;", variable)


def evaluate(operator, parameters, result, kind="x:String"):
    return activity("EvaluateExpression", f'<InArgument x:TypeArguments="x:String" x:Key="ExpressionOperator">{operator}</InArgument>'
                    f'<InArgument x:TypeArguments="s:Object[]" x:Key="Parameters">[New Object() {{ {parameters} }}]</InArgument>{TEXT.format(" x:Key=" + chr(34) + "TargetType" + chr(34)).replace('Value="x:String"', f'Value="{kind}"')}'
                    f'<OutArgument x:TypeArguments="x:Object" x:Key="Result">[{result}]</OutArgument>')


def rule_xaml(blocks, other=None):
    """A classic real-time workflow with one or more (conditions, then) blocks, which run in order: if every condition is true, do one thing. Conditions are (operator, column, table) or
    (operator, column, table, what to compare with): columns on the same record, or a choice's values as whole numbers. A table other
    than the first condition's is a record that a lookup points to: other says which, as related() writes it, or as {table: related()}
    when there are several."""
    return _document("".join(_numbered(_block(conditions, then, blocks[0][0][0][2], other), i) for i, (conditions, then) in enumerate(blocks)))


def _numbered(block, i):
    """Every step in a rule needs its own number. A block uses three, so the second one's start at 4."""
    return re.sub(r"(ConditionStep|ConditionBranchStep|UpdateStep|StopWorkflowStep)([123])(?!\d)", lambda m: f"{m[1]}{int(m[2]) + 3 * i}", block)


def _block(conditions, then, primary, other):
    null_type = '<InArgument x:TypeArguments="s:Type"><mxswa:ReferenceLiteral x:TypeArguments="s:Type"><x:Null /></mxswa:ReferenceLiteral></InArgument>'
    variables, steps, n, last = ['<Variable x:TypeArguments="x:Boolean" Default="False" Name="ConditionBranchStep2_condition" />'], [], 0, None

    def get(column, table):
        nonlocal n
        n += 1
        variables.append(f'<Variable x:TypeArguments="x:Object" Name="ConditionBranchStep2_{n}" />')
        entity = "primaryEntity" if table == primary else other[table] if isinstance(other, dict) else other
        steps.append(f'<mxswa:GetEntityProperty Attribute="{column}" Entity="[InputEntities(&quot;{entity}&quot;)]" EntityName="{table}" Value="[ConditionBranchStep2_{n}]">'
                     f"<mxswa:GetEntityProperty.TargetType>{null_type}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>")
        return f"ConditionBranchStep2_{n}"

    def flag():
        nonlocal n
        n += 1
        variables.append(f'<Variable x:TypeArguments="x:Boolean" Default="False" Name="ConditionBranchStep2_{n}" />')
        return f"ConditionBranchStep2_{n}"

    for operator, column, table, *against in conditions:
        operand = get(column, table)
        held = []
        for a in against:
            if isinstance(a, int):  # a choice's value
                n += 1
                variables.append(f'<Variable x:TypeArguments="x:Object" Name="ConditionBranchStep2_{n}" />')
                held.append(f"ConditionBranchStep2_{n}")
                steps.append(evaluate("CreateCrmType", f"Microsoft.Xrm.Sdk.Workflow.WorkflowPropertyType.OptionSetValue, &quot;{a}&quot;, &quot;Picklist&quot;", held[-1], "mxs:OptionSetValue"))
            else:
                held.append(get(a, table))
        parameters = f'<InArgument x:TypeArguments="s:Object[]" x:Key="Parameters">[New Object() {{ {", ".join(held)} }}]</InArgument>' if held else '<x:Null x:Key="Parameters" />'
        result = flag()
        steps.append(activity("EvaluateCondition", f'<InArgument x:TypeArguments="mxsq:ConditionOperator" x:Key="ConditionOperator">{operator}</InArgument>{parameters}'
                              f'<InArgument x:TypeArguments="x:Object" x:Key="Operand">[{operand}]</InArgument><OutArgument x:TypeArguments="x:Boolean" x:Key="Result">[{result}]</OutArgument>'))
        if last:
            both = flag()
            steps.append(activity("EvaluateLogicalCondition", f'<InArgument x:TypeArguments="mxsq:LogicalOperator" x:Key="LogicalOperator">And</InArgument><InArgument x:TypeArguments="x:Boolean" x:Key="LeftOperand">[{last}]</InArgument>'
                                  f'<InArgument x:TypeArguments="x:Boolean" x:Key="RightOperand">[{result}]</InArgument><OutArgument x:TypeArguments="x:Boolean" x:Key="Result">[{both}]</OutArgument>'))
            result = both
        last = result
    listed = lambda v, a: f'<sco:Collection x:TypeArguments="Variable" x:Key="Variables">{v}</sco:Collection><sco:Collection x:TypeArguments="Activity" x:Key="Activities">{a}</sco:Collection>'
    steps.append(activity("ConditionBranch", f'<InArgument x:TypeArguments="x:Boolean" x:Key="Condition">[{last}]</InArgument>',
                          activity("Composite", "", listed("", then), "ConditionBranchStep2", 'x:Key="Then" ') + '<x:Null x:Key="Else" />', "ConditionBranchStep2"))
    return activity("ConditionSequence", '<InArgument x:TypeArguments="x:Boolean" x:Key="Wait">False</InArgument>',
                    listed("".join(variables), "".join(steps)) + '<x:Boolean x:Key="ContainsElseBranch">False</x:Boolean>', "ConditionStep1")


def _document(body):
    name = "XrmWorkflow00000000000000000000000000000000"
    clr = lambda prefix, space, assembly, version=SDK: f'xmlns:{prefix}="clr-namespace:{space};assembly={assembly}, {version}"'
    net = lambda key: f"Version=4.0.0.0, Culture=neutral, PublicKeyToken={key}"
    spaces = " ".join([clr("mva", "Microsoft.VisualBasic.Activities", "System.Activities", net("31bf3856ad364e35")), clr("mxs", "Microsoft.Xrm.Sdk", "Microsoft.Xrm.Sdk"),
                       clr("mxsq", "Microsoft.Xrm.Sdk.Query", "Microsoft.Xrm.Sdk"), clr("mxswa", "Microsoft.Xrm.Sdk.Workflow.Activities", "Microsoft.Xrm.Sdk.Workflow"),
                       clr("s", "System", "mscorlib", net("b77a5c561934e089")), clr("scg", "System.Collections.Generic", "mscorlib", net("b77a5c561934e089")),
                       clr("sco", "System.Collections.ObjectModel", "mscorlib", net("b77a5c561934e089"))])
    both = ("InputEntities", "CreatedEntities")
    return (f'<Activity x:Class="{name}" xmlns="http://schemas.microsoft.com/netfx/2009/xaml/activities" {spaces} xmlns:this="clr-namespace:" xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"><x:Members>'
            + "".join(f'<x:Property Name="{e}" Type="InArgument(scg:IDictionary(x:String, mxs:Entity))" />' for e in both) + "</x:Members>"
            + "".join(f'<this:{name}.{e}><InArgument x:TypeArguments="scg:IDictionary(x:String, mxs:Entity)" /></this:{name}.{e}>' for e in both)
            + f"<mva:VisualBasic.Settings>Assembly references and imported namespaces for internal implementation</mva:VisualBasic.Settings><mxswa:Workflow>{body}</mxswa:Workflow></Activity>")


def stop(message):
    """Refuse the save and show the message. Laid out as Dataverse does it: an import empties a message written straight into Reason."""
    return ('<Sequence DisplayName="StopWorkflowStep3"><Sequence.Variables><Variable x:TypeArguments="x:Object" Name="StopWorkflowStep3_1" /></Sequence.Variables>' + literal(message, "StopWorkflowStep3_1")
            + '<TerminateWorkflow DisplayName="StopWorkflowStep3" Exception="[New Microsoft.Xrm.Sdk.InvalidPluginExecutionException(Microsoft.Xrm.Sdk.OperationStatus.Canceled)]" '
            'Reason="[DirectCast(StopWorkflowStep3_1, System.String)]" /></Sequence>')


def copy(table, source, target):
    """Set one column of the record to another."""
    temp, null_type = "CreatedEntities(&quot;primaryEntity#Temp&quot;)", '<InArgument x:TypeArguments="s:Type"><mxswa:ReferenceLiteral x:TypeArguments="s:Type"><x:Null /></mxswa:ReferenceLiteral></InArgument>'
    return (f'<Sequence DisplayName="UpdateStep3"><Sequence.Variables><Variable x:TypeArguments="x:Object" Name="UpdateStep3_1" /></Sequence.Variables>'
            f'<Assign x:TypeArguments="mxs:Entity" To="[{temp}]" Value="[New Microsoft.Xrm.Sdk.Entity(&quot;{table}&quot;)]" /><Assign x:TypeArguments="s:Guid" To="[{temp}.Id]" Value="[InputEntities(&quot;primaryEntity&quot;).Id]" />'
            f'<mxswa:GetEntityProperty Attribute="{source}" Entity="[InputEntities(&quot;primaryEntity&quot;)]" EntityName="{table}" Value="[UpdateStep3_1]"><mxswa:GetEntityProperty.TargetType>{null_type}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>'
            f'<mxswa:SetEntityProperty Attribute="{target}" Entity="[{temp}]" EntityName="{table}" Value="[UpdateStep3_1]"><mxswa:SetEntityProperty.TargetType>{null_type}</mxswa:SetEntityProperty.TargetType></mxswa:SetEntityProperty>'
            f'<mxswa:UpdateEntity DisplayName="UpdateStep3" Entity="[{temp}]" EntityName="{table}" /></Sequence>')


def related(column, table):
    """The record one of our lookups points to, the way a rule names it."""
    return f"related_appbase_{column}#{table}"


def join(table, *parts):
    """Set the record's name to some parts in a row. A part is some text, (column,) on the record, or (lookup, its table, column)."""
    temp, variables, steps, held = "CreatedEntities(&quot;primaryEntity#Temp&quot;)", ["UpdateStep3_1"], [], []

    for p in parts:
        v = f"UpdateStep3_{len(variables) + 1}"
        variables.append(v)
        held.append(v)
        if isinstance(p, str):
            steps.append(literal(p, v))
        else:
            entity, owner, column = ("primaryEntity", table, p[0]) if len(p) == 1 else (related(p[0], p[1]), p[1], p[2])
            steps.append(f'<mxswa:GetEntityProperty Attribute="{column}" Entity="[InputEntities(&quot;{entity}&quot;)]" EntityName="{owner}" Value="[{v}]">'
                         f"<mxswa:GetEntityProperty.TargetType>{TEXT.format('')}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>")
    steps.append(evaluate("Add", ", ".join(held), variables[0]))
    return ('<Sequence DisplayName="UpdateStep3"><Sequence.Variables>' + "".join(f'<Variable x:TypeArguments="x:Object" Name="{v}" />' for v in variables) + "</Sequence.Variables>"
            f'<Assign x:TypeArguments="mxs:Entity" To="[{temp}]" Value="[New Microsoft.Xrm.Sdk.Entity(&quot;{table}&quot;)]" /><Assign x:TypeArguments="s:Guid" To="[{temp}.Id]" Value="[InputEntities(&quot;primaryEntity&quot;).Id]" />'
            + "".join(steps) + f'<mxswa:SetEntityProperty Attribute="appbase_name" Entity="[{temp}]" EntityName="{table}" Value="[{variables[0]}]"><mxswa:SetEntityProperty.TargetType>{TEXT.format("")}</mxswa:SetEntityProperty.TargetType></mxswa:SetEntityProperty>'
            f'<mxswa:UpdateEntity DisplayName="UpdateStep3" Entity="[{temp}]" EntityName="{table}" /></Sequence>')


def rule(dv, name, table, columns, conditions, then=None, on_create=True, other=None, description=""):
    """Make a rule in the solution and turn it on. One with the same name is changed in place, so it keeps its ID and an upgrade
    changes it too. columns are the ones whose changes start it. For a rule that does one of several things, pass a list of
    (conditions, then) blocks as the conditions, and no then."""
    body = {"name": name, "description": description, "category": 0, "type": 1, "mode": 1, "primaryentity": table, "scope": 4, "runas": 0, "ondemand": False,
            "subprocess": False, "triggeroncreate": on_create, "triggeronupdateattributelist": columns, "createstage": 40, "updatestage": 40, "languagecode": 1033,
            "xaml": rule_xaml([(conditions, then)] if then else conditions, other)}
    found = dv.get(f"workflows?$select=workflowid,statecode&$filter=name eq '{name.replace(chr(39), chr(39) * 2)}' and type eq 1 and category eq 0")["value"]
    if found:
        r = found[0]
        if r["statecode"]:
            dv.patch(f"workflows({r['workflowid']})", {"statecode": 0, "statuscode": 1})
        dv.patch(f"workflows({r['workflowid']})", {k: v for k, v in body.items() if k not in ("category", "type", "primaryentity", "languagecode")})
    else:
        r = dv.post("workflows", body, {"Prefer": "return=representation"})
    dv.patch(f"workflows({r['workflowid']})", {"statecode": 1, "statuscode": 2})
    if dv.solution:
        schema.add_to_solution(dv, r["workflowid"], 29)  # a rule isn't in a solution until it's added
    print(f"  rule on: {name}")


def named(table, parts, when=()):
    """The blocks for rule() that make the record's name from parts, leaving out the ones that are empty. Each part is (text before it,
    the part as in join(), whether it can be empty). The text before the first part that's there is dropped. when adds conditions to every block."""
    blocks, loose = [], [i for i, p in enumerate(parts) if p[2]]
    for mix in itertools.product((True, False), repeat=len(loose)):
        there = dict(zip(loose, mix))
        kept = [p for i, p in enumerate(parts) if there.get(i, True)]
        empty = [("NotNull" if there[i] else "Null", parts[i][1][-1], table if len(parts[i][1]) == 1 else parts[i][1][1]) for i in loose]
        if kept:
            blocks.append(([("NotNull", "createdon", table), *when, *empty], join(table, *[x for n, (before, part, _) in enumerate(kept) for x in ([before] if n and before else []) + [part]])))
    return blocks


def name_from(dv, name, table, watch, parts, description=""):
    """Keep the record's name made of parts, as in named()."""
    rule(dv, name, table, watch, named(table, parts), other={p[1]: related(p[0], p[1]) for _, p, _ in parts if len(p) == 3}, description=description)
