# Commands (valid once M01 is done)
| Purpose | Command |
|---|---|
| Run desktop app | `cd apps/desktop && npm run tauri dev` |
| Frontend build / lint / test | `cd apps/desktop && npm run build` / `npm run lint` / `npm test` |
| Rust check | `cd apps/desktop/src-tauri && cargo fmt --check && cargo clippy && cargo test` |
| Go check (from M02) | `cd services/backend && gofmt -l . && go vet ./... && go test ./...` |
| Server stack (from M02) | `docker compose up -d --build` |
| Packages | `cd apps/desktop && npm run tauri build` |
