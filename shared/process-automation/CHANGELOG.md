# Process Automation Changelog

All notable changes to the Process Automation solution are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## Unreleased

### Removed
- **Breaking:** the "List SharePoint Content" flow and the SharePoint connection reference `appbase_sharedsharepointonline_9fb4f`. The flow moved to Knowledge Management, the only solution that used it. Install App Base - Knowledge Management 1.9.0.0 before or along with this version if you use the KM Catalog app.
