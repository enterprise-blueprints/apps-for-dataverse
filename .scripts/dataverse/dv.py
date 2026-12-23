"""A small Dataverse Web API client for the build scripts.

    from dv import Dataverse
    apps = Dataverse("DOMAINS", solution="appbase_investigations")
    apps.get("EntityDefinitions(LogicalName='appbase_investigation')?$select=SchemaName")

An environment is a full URL, such as https://contoso.crm.dynamics.com/, or a
name from .config/environments.json (see .config/environments-template.json).
Tokens come from the Azure CLI, so run `az login` for the environment's tenant
first. Every metadata change made through an instance with a solution goes into
that solution, through the MSCRM.SolutionUniqueName header.

See docs/building.md for the workflow these scripts support.
"""
import json
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / ".config" / "environments.json"


def env_url(env):
    """Turn an environment name from .config/environments.json, or a URL, into a URL ending in /."""
    if env.startswith("https://"):
        return env.rstrip("/") + "/"
    if not CONFIG.exists():
        raise SystemExit(f"No {CONFIG.relative_to(ROOT)}. Copy .config/environments-template.json to it, or pass a URL.")
    envs = json.loads(CONFIG.read_text(encoding="utf-8"))["Environments"]
    if env not in envs:
        raise SystemExit(f"'{env}' isn't in {CONFIG.relative_to(ROOT)}. Known: {', '.join(envs)}.")
    return envs[env].rstrip("/") + "/"


class Dataverse:
    def __init__(self, env, solution=None, retries=4):
        self.url = env_url(env)
        self.solution = solution
        self.retries = retries
        self._token = None
        self._token_time = 0

    def token(self):
        # Tokens last about an hour, so get a new one after 45 minutes; a long script outlives the first.
        if not self._token or time.time() - self._token_time > 45 * 60:
            az = shutil.which("az") or shutil.which("az.cmd")
            if not az:
                raise SystemExit("The Azure CLI (az) isn't on PATH.")
            result = subprocess.run([az, "account", "get-access-token", "--resource", self.url.rstrip("/"),
                                     "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True)
            if result.returncode or not result.stdout.strip():
                raise SystemExit(f"Couldn't get a token for {self.url}. Run `az login --tenant <tenant>` first.\n{result.stderr}")
            self._token = result.stdout.strip()
            self._token_time = time.time()
        return self._token

    def call(self, method, path, body=None, headers=None, in_solution=True):
        """Call the Web API. path is relative to /api/data/v9.2/. Returns the parsed JSON, or {} for no content.

        Network timeouts are retried, because metadata calls are slow and sometimes drop.
        An HTTP error is raised as urllib.error.HTTPError; read e.read() for Dataverse's message.
        """
        h = {"Authorization": "Bearer " + self.token(), "Content-Type": "application/json", "Accept": "application/json",
             "OData-Version": "4.0", "OData-MaxVersion": "4.0"}
        if self.solution and in_solution and method != "GET":
            h["MSCRM.SolutionUniqueName"] = self.solution
        if headers:
            h.update(headers)
        url = self.url + "api/data/v9.2/" + urllib.parse.quote(path, safe="/?&=$(),.'@:%")
        data = None if body is None else json.dumps(body).encode()
        for attempt in range(self.retries):
            request = urllib.request.Request(url, method=method, data=data, headers=h)
            try:
                with urllib.request.urlopen(request, timeout=300) as response:
                    raw = response.read()
                    return json.loads(raw) if raw else {}
            except urllib.error.HTTPError as e:
                if e.code == 401 and attempt == 0:  # the token expired; get a new one and try once more
                    self._token = None
                    request = urllib.request.Request(url, method=method, data=data, headers={**h, "Authorization": "Bearer " + self.token()})
                    with urllib.request.urlopen(request, timeout=300) as response:
                        raw = response.read()
                        return json.loads(raw) if raw else {}
                raise
            except (urllib.error.URLError, TimeoutError) as e:
                if attempt == self.retries - 1:
                    raise
                print(f"  retrying after: {e}", flush=True)
                time.sleep(10)

    def get(self, path):
        return self.call("GET", path)

    def post(self, path, body, headers=None):
        return self.call("POST", path, body, headers)

    def patch(self, path, body):
        return self.call("PATCH", path, body)

    def delete(self, path):
        return self.call("DELETE", path)

    def exists(self, path):
        try:
            self.get(path)
            return True
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return False
            raise

    def all(self, path):
        """GET a collection, following @odata.nextLink."""
        out, page = [], self.get(path)
        while True:
            out += page.get("value", [])
            link = page.get("@odata.nextLink")
            if not link:
                return out
            page = self.get(link.split("/api/data/v9.2/", 1)[1])

    def publish_all(self):
        self.call("POST", "PublishAllXml", {}, in_solution=False)


def error_text(e):
    """Dataverse's message from an HTTPError."""
    try:
        return json.loads(e.read())["error"]["message"]
    except Exception:
        return str(e)
