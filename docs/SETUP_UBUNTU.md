# Ubuntu setup (run yourself; no AI needed)

    sudo apt update
    sudo apt install -y git curl wget file build-essential python3 sqlite3 libwebkit2gtk-4.1-dev libxdo-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev

- Go: follow https://go.dev/doc/install
- Rust: follow https://rustup.rs
- Node.js (current LTS, build tool only): follow https://nodejs.org/en/download
- Docker Engine and Compose (needed from M02): https://docs.docker.com/engine/install/ubuntu/
- VS Code with the GitHub Copilot extension.

Check:

    git --version && go version && rustc --version && cargo --version && node -v && npm -v

Write the versions into `docs/state/DECISIONS.md`.
If something fails, compare with https://v2.tauri.app/start/prerequisites/
