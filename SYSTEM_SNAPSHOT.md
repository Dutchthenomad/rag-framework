# System Snapshot

- Timestamp: Thu 09/11/2025 19:10 (local)
- Host: AUTODIDACT (User: nomad)
- Workspace root: C:\\Users\\nomad

## Hardware
- CPU: AMD Ryzen 5 5500 — 6 cores / 12 threads @ 3.6 GHz
- RAM: 32 GB
- GPU: NVIDIA GeForce RTX 4060
- Storage:
  - C: 943.13 GB NTFS (Free: 134.87 GB)
  - F: 476.94 GB NTFS (Free: 350.82 GB)

## OS & WSL
- Windows: Microsoft Windows 11 Home, 24H2
  - Version: 10.0.26100 (Build 26100) [Patch level observed earlier: .5074]
- WSL2:
  - Default distro: Ubuntu (Version 2)
  - Additional: docker-desktop (Version 2)

## Languages & Tools
- Python: 3.13.7
  - pip: 25.2
  - py launcher: 3.13.7
- Node.js: v22.15.0
  - npm: 10.9.2
- Git: 2.51.0.windows.1
- Docker: 28.4.0
  - Compose: v2.39.2-desktop.1
- Conda: not found on PATH (Windows side)
- Rust: rustup installed; no default toolchain set

## Key Paths
- Python: `C:\\Program Files\\Python313\\python.exe`
- pip: `C:\\Program Files\\Python313\\Scripts\\pip.exe`
- Node/npm: `C:\\Program Files\\nodejs\\` (`node.exe`, `npm.cmd`)
- Git: `C:\\Program Files\\Git\\cmd\\git.exe`
- Rustup: `C:\\Users\\nomad\\.cargo\\bin\\`
- WSL default: Ubuntu (v2)

## Developer Notes
- Policy: All Python virtual environments will be run via containers to minimize local conflicts.
  - Example: `docker run -it --rm -v %CD%:/work -w /work python:3.13 bash`
- Recommendations:
  - Rust: run `rustup default stable` to install and set a default toolchain.
  - Node: if desired, upgrade to Node 24.x (via installer or `nvm-windows`), else stay on 22.x.
  - Conda: omit on Windows if containerizing Python; alternatively install Miniforge and `conda init powershell` if needed.

