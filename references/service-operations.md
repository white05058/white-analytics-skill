# Service Operations

Use this reference for starting, stopping, restarting, or diagnosing slow/frozen services under `D:\專案`.

## Principles

- Confirm the active project and intended service before stopping processes.
- Inspect command lines, not just process names.
- Stop restart wrappers/watchers as well as child servers.
- Confirm listener ports after a short wait.
- Avoid killing unrelated Chrome, Node, Python, or Electron processes.

## Discovery Commands

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.CommandLine -like '*D:\專案*' } |
  Select-Object ProcessId, ParentProcessId, Name, CommandLine

Get-NetTCPConnection -State Listen |
  Select-Object LocalAddress, LocalPort, OwningProcess
```

## Startup Scripts

Top-level scripts may start several apps and a Cloudflare tunnel. Read scripts before modifying them:

- `start_all_projects.cmd`
- `start_all_projects.ps1`
- `stop_all_projects.cmd`
- `stop_all_projects.ps1`
- `start_cloudflared_tunnel.cmd`
- `start_cloudflared_tunnel_hidden.vbs`

## Slow Response Checklist

1. Check whether a DB is locked or WAL has grown.
2. Check active background analysis or AI learning jobs.
3. Check duplicate servers on the same port.
4. Check Cloudflare tunnel status separately from local server health.
5. Check browser session replacement only after server health is confirmed.

