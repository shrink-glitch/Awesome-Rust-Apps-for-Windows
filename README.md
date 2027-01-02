# Awesome Open-Source Rust Apps for Windows

Looking for Rust apps you can actually install on Windows? Here are <!--count-->558<!--/count--> of them: terminals, editors, command-line tools, media tools, system utilities, games, AI apps and more. Each one is open source and has a real Windows installer, package or release. Built on a Windows filter of [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) and [awesome-rust](https://github.com/rust-unofficial/awesome-rust), plus many popular apps those lists were missing.

[![Screenshot of the searchable site](docs/screenshot.png)](https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/)

**Browse it as a searchable site:** https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/

## How apps were selected

1. **Starting point.** Every app from [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0) was checked, and only those with real Windows support were kept.
2. **awesome-rust.** The Applications and Development tools sections of [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) (CC0 1.0) were checked the same way. Projects that ship Windows builds under an open-source licence were added; servers, blockchain nodes and libraries were left out.
3. **Extended.** Many well-known apps those lists do not cover were added, found through GitHub search, winget/Scoop/Chocolatey, other curated lists and community posts.
4. **Verified.** Each app is written in Rust, has an open-source licence, is not archived, and has real Windows support: a Windows installer (`.exe`/`.msi`), a winget/Scoop/Chocolatey package, a Windows release build, or a stated Windows platform.

Left out: macOS-only apps, apps that only *plan* Windows support or run only through WSL, source-available or non-open-source licences, and libraries or frameworks. Apps marked *beta*/*preview* have early-stage Windows builds.

Star counts are refreshed weekly by a GitHub Action, which also flags archived or missing repositories.

## Contents

- [Tools & Utilities](#tools--utilities) (259)
- [Communication](#communication) (4)
- [Cloud Storage](#cloud-storage) (3)
- [Database](#database) (15)
- [Development](#development) (56)
- [Finance](#finance) (7)
- [Notes & Writing](#notes--writing) (18)
- [Office](#office) (2)
- [Productivity](#productivity) (20)
- [Reading & Research](#reading--research) (5)
- [Input Methods](#input-methods) (3)
- [Graphics & Design](#graphics--design) (19)
- [Video & Audio](#video--audio) (41)
- [Games](#games) (18)
- [AI & Machine Learning](#ai--machine-learning) (88)

## Tools & Utilities

- [Terminals & SSH](#terminals--ssh) (33)
- [Network & Proxy](#network--proxy) (26)
- [API & Traffic Debugging](#api--traffic-debugging) (6)
- [System Monitors & Disk Tools](#system-monitors--disk-tools) (31)
- [Download Managers](#download-managers) (10)
- [Git, DevOps & Code Search](#git-devops--code-search) (32)
- [Code Editors & IDEs](#code-editors--ides) (10)
- [Browsers & Link Routing](#browsers--link-routing) (6)
- [Launchers, Docks & Clipboard](#launchers-docks--clipboard) (12)
- [Input, Remote & Device Control](#input-remote--device-control) (16)
- [File, Media & Document Tools](#file-media--document-tools) (31)
- [Command-Line Utilities](#command-line-utilities) (17)
- [Notes, Tasks & Mail](#notes-tasks--mail) (8)
- [Security & Encryption](#security--encryption) (15)
- [Privacy & Misc](#privacy--misc) (6)

### Terminals & SSH

- [Alacritty](https://github.com/alacritty/alacritty) - A GPU-accelerated terminal emulator focused on simplicity and performance. `Windows · macOS · Linux`
- [Warp](https://github.com/warpdotdev/warp) - A terminal with built-in AI agent features, with its client source released under AGPL-3.0. `Windows · macOS · Linux`
- [Starship](https://github.com/starship/starship) - A customizable cross-shell prompt that shows contextual information about the current directory and tools. `Windows · macOS · Linux`
- [Nushell](https://github.com/nushell/nushell) - A shell that treats command output as structured data such as tables and records. `Windows · macOS · Linux`
- [zoxide](https://github.com/ajeetdsouza/zoxide) - A directory-jumping command that learns frequently used paths, as a replacement for cd. `Windows · macOS · Linux`
- [Zellij](https://github.com/zellij-org/zellij) - A terminal workspace and multiplexer with layouts, panes, tabs and a plugin system. `Windows · macOS · Linux`
- [Atuin](https://github.com/atuinsh/atuin) - A shell history replacement that stores history in a searchable database with optional encrypted sync. `Windows · macOS · Linux`
- [WezTerm](https://github.com/wezterm/wezterm) - A GPU-accelerated terminal emulator and multiplexer configured with Lua. `Windows · macOS · Linux`
- [Rio](https://github.com/raphamorim/rio) - A GPU-accelerated terminal emulator built on WebGPU. `Windows · macOS · Linux`
- [McFly](https://github.com/cantino/mcfly) - Replaces shell history search with a smarter, context-aware search. `Windows · macOS · Linux`
- [tealdeer](https://github.com/tealdeer-rs/tealdeer) - Fast tldr client that shows simplified community-maintained command-line help pages. `Windows · macOS · Linux`
- [Pebrel](https://github.com/Kuddev/pebrel) - A GPU-accelerated terminal with SSH workspaces and first-class AI CLI workflows. `Windows · macOS · Linux`
- [psmux](https://github.com/psmux/psmux) - A native Windows terminal multiplexer compatible with tmux commands, written in Rust. `Windows`
- [brush](https://github.com/reubeno/brush) - A bash- and POSIX-compatible shell. `Windows · macOS · Linux`
- [OxideTerm](https://github.com/AnalyseDeCircuit/oxideterm) - Native terminal and remote-access client supporting SSH, Mosh, SFTP, Docker, Serial, Telnet, RDP/VNC/SPICE and tunnels, with a built-in IDE and AI/MCP integration. `Windows · macOS · Linux`
- [Sheprd](https://github.com/sheprd-labs/sheprd) - A native client for viewing terminal sessions, workspaces, and agent activity. `Windows · macOS · Linux`
- [tty7](https://github.com/l0ng-ai/tty7) - A terminal workbench with persistent sessions, SSH, and coding agent support. `Windows · macOS · Linux`
- [OmnySSH](https://github.com/timhartmann7/omnyssh) - An SSH client and server manager with GUI and TUI, tabbed terminals, SFTP and live metrics. `Windows · macOS · Linux`
- [IntelliShell](https://github.com/lasantosr/intelli-shell) - Bookmarks, searches and fills in command templates in your shell. `Windows · macOS · Linux`
- [ShellRS](https://github.com/since2006/shell-rs) - A cross-platform SSH client with GPU-rendered UI, host management, SFTP, and port forwarding. `Windows · macOS · Linux`
- [con](https://github.com/nowledge-co/con-terminal) - A GPU-accelerated terminal emulator with a terminal-native AI harness. `Windows · macOS · Linux`
- [Oryxis](https://github.com/wilsonglasser/oryxis) - A modern SSH client and terminal with an encrypted vault, SFTP, and port forwarding. `Windows · macOS · Linux`
- [RSSH](https://github.com/rssh-org/rssh) - A cross-platform SSH workspace with SFTP, containers, Kubernetes, and AI-assisted operations. `Windows · macOS · Linux`
- [MyXterm](https://github.com/adramelech/MyXterm) - An SSH, SFTP, RDP, Telnet and serial workstation with saved sessions and tabs. `Windows · macOS · Linux`
- [Hatoba](https://github.com/scarletkc/Hatoba) - A desktop SSH client with an AI assistant and end-to-end encrypted sync. `Windows · macOS · Linux`
- [ThinkTerm](https://github.com/RoversX/ThinkTerm) - A terminal with persistent sessions and AI agent support across devices. `Windows · macOS · Linux`
- [Reach](https://github.com/alexandrosnt/Reach) - An SSH client with tabbed terminals, an SFTP file browser and port forwarding. `Windows · macOS · Linux`
- [SwitchShuttle](https://github.com/s00d/switchshuttle) - A system tray app that runs predefined commands in your terminal of choice. `Windows · macOS · Linux`
- [tern](https://github.com/your-moon/tern) - A native SSH client with saved hosts, SFTP, splits, and snippets. `Windows · macOS · Linux` _(Windows build is a preview)_
- [buffTerm](https://github.com/shaguocgl/buff-term) - AI-powered desktop SSH manager for natural-language server management. `Windows · macOS`
- [SSHFire](https://github.com/aralozaltin/sshfire) - A desktop SSH client with saved servers, tabbed terminals, SFTP, and live server metrics. `Windows · macOS · Linux`
- [TunnelFlow](https://github.com/XRSec/TunnelFlow) - Cross-platform SSH tunnel and port forwarding manager. `Windows · macOS · Linux`
- [Trinidad Head](https://github.com/nicedreamzapp/trinidad-head) - A cross-platform terminal with neon glass windows and AI agent support. `Windows · macOS · Linux`

### Network & Proxy

- [Clash Verge](https://github.com/clash-verge-rev/clash-verge-rev) - A cross-platform Clash Meta GUI client for Windows, macOS, and Linux. `Windows · macOS · Linux`
- [Sniffnet](https://github.com/GyulyVGC/sniffnet) - A cross-platform app to comfortably monitor your network traffic. `Windows · macOS · Linux`
- [EasyTier](https://github.com/EasyTier/EasyTier) - Decentralized mesh VPN with WireGuard support, with CLI and GUI clients. `Windows · macOS · Linux`
- [rathole](https://github.com/rathole-org/rathole) - A lightweight reverse proxy for NAT traversal, an alternative to frp and ngrok. `Windows · macOS · Linux`
- [gping](https://github.com/orf/gping) - Ping tool that plots latency to hosts as a live terminal graph. `Windows · macOS · Linux`
- [bore](https://github.com/ekzhang/bore) - A simple CLI for exposing local ports through a tunnel. `Windows · macOS · Linux`
- [Trippy](https://github.com/fujiapple852/trippy) - A network diagnostic tool combining traceroute and ping in a terminal UI. `Windows · macOS · Linux`
- [miniserve](https://github.com/svenstaro/miniserve) - Serves files and folders over HTTP from the command line. `Windows · macOS · Linux`
- [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) - The VPN client app for the Mullvad VPN service, with a daemon and CLI written in Rust. `Windows · macOS · Linux`
- [RustNet](https://github.com/domcyrus/rustnet) - A terminal tool that shows which applications are making network connections, with per-process traffic and connection state. `Windows · macOS · Linux`
- [simple-http-server](https://github.com/TheWaWaR/simple-http-server) - A simple static file HTTP server with uploads and HTTPS. `Windows · macOS · Linux`
- [AdGuardian-Term](https://github.com/lissy93/AdGuardian-Term) - Real-time traffic monitoring and statistics for an AdGuard Home instance in the terminal. `Windows · macOS · Linux` _(Requires AdGuard Home)_
- [kftray](https://github.com/hcavarsan/kftray) - Manager for kubectl port-forwards and reverse tunnels to expose local services, with GUI and TUI. `Windows · macOS · Linux`
- [Nostr VPN](https://github.com/mmalmi/nostr-vpn) - A private mesh VPN with local keys and no provider account. `Windows · macOS · Linux`
- [SiteOne Crawler](https://github.com/janreges/siteone-crawler) - A website crawler and analyzer for SEO, security, accessibility and performance. `Windows · macOS · Linux`
- [Zephyr](https://github.com/Juwan-Hwang/Zephyr) - A cross-platform Mihomo (Clash Meta) desktop proxy client. `Windows · macOS · Linux`
- [http](https://github.com/thecoshman/http) - Serves a folder over HTTP quickly and simply. `Windows`
- [Crossbow](https://github.com/Richard-Zhang1019/Crossbow) - A desktop proxy client for macOS and Windows with Mihomo and sing-box support. `Windows · macOS · Linux`
- [unifly](https://github.com/hyperb1iss/unifly) - A CLI and TUI for managing UniFi network controllers. `Windows · macOS · Linux` _(Requires a UniFi controller)_
- [Tunnet](https://github.com/tunnetio/Tunnet) - Connects your machines into a private mesh network, with public tunnels. `Windows · macOS · Linux`
- [sping](https://github.com/LambdaBytes/sping) - A modern ping with real-time diagnostics, quality scoring and multi-target mode. `Windows · macOS · Linux`
- [Whilo Trace](https://github.com/Whilo-Labs/whilo-trace) - Network diagnostic tool for tracing routes and monitoring latency and packet loss. `Windows · macOS · Linux`
- [Clash of Rust](https://github.com/Fu021/Clash-of-Rust) - A cross-platform Mihomo proxy client for desktop and Android. `Windows · macOS · Linux`
- [MoonProxy Desktop](https://github.com/MoonProxyHQ/moonproxy-desktop) - A desktop GUI for the FRP client (frpc) for NAT traversal and tunnels. `Windows · macOS`
- [rkik](https://github.com/aguacero7/rkik) - A command-line tool for querying and inspecting NTP and NTS time servers. `Windows · Linux`
- [Zond](https://github.com/zond-rs/zond) - Network scanner for discovering hosts, ports, services, and patched distro vulnerabilities. `Windows · macOS · Linux`

### API & Traffic Debugging

- [Yaak](https://github.com/mountain-loop/yaak) - A desktop API client for REST, GraphQL, WebSocket, SSE, and gRPC. `Windows · macOS · Linux`
- [ATAC](https://github.com/Julien-cpsn/ATAC) - A terminal-based API client similar to Postman. `Windows · macOS · Linux`
- [Proxelar](https://github.com/emanuele-em/proxelar) - A scriptable proxy for inspecting, intercepting, replaying and rewriting HTTP(S) and WebSocket traffic. `Windows · macOS · Linux`
- [Cyber API](https://github.com/vicanso/cyberapi) - A native desktop client for sending and debugging API requests. `Windows · macOS · Linux`
- [ProxyCrab](https://github.com/Yricky/proxycrab) - An HTTP/HTTPS traffic inspector and debugger with Lua scripting and session sharing. `Windows · macOS · Linux`
- [Librium](https://github.com/Daloshka/Librium) - A desktop HTTP, HTTPS, and WebSocket inspector with request history. `Windows · macOS · Linux`

### System Monitors & Disk Tools

- [Argus](https://github.com/Ray-lea/Argus) - A task manager for Windows built with Rust and GPUI. `Windows`
- [Czkawka / Krokiet](https://github.com/qarmin/czkawka) - A tool that finds duplicate files, empty folders, similar images and other redundant files, with GUI and CLI front ends. `Windows · macOS · Linux`
- [bottom](https://github.com/ClementTsang/bottom) - A terminal-based process and system resource monitor with graphs. `Windows · macOS · Linux`
- [dust](https://github.com/bootandy/dust) - Disk usage tool, a more intuitive du with a directory tree and bar chart. `Windows · macOS · Linux`
- [bandwhich](https://github.com/imsnif/bandwhich) - Shows current network bandwidth use by process, connection and remote host. `Windows · macOS · Linux` _(Requires Npcap)_
- [NeoHtop](https://github.com/Abdenasser/neohtop) - A lightweight cross-platform system monitor with process management. `Windows · macOS · Linux`
- [MangoDisk](https://github.com/harry0703/MangoDisk) - Disk cleanup, storage analysis, and privacy protection for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [dua](https://github.com/Byron/dua-cli) - Interactive terminal tool to view disk space usage and delete unwanted data. `Windows · macOS · Linux`
- [Pueue](https://github.com/Nukesor/pueue) - Queues and manages long-running shell commands in the background. `Windows · macOS · Linux`
- [procs](https://github.com/dalance/procs) - A modern replacement for ps with colored, searchable process lists. `Windows · macOS · Linux`
- [netwatch](https://github.com/matthart1983/netwatch) - Network diagnostics in the terminal for traffic, connections and network behaviour. `Windows · macOS · Linux`
- [disktree](https://github.com/tobi/disktree) - A disk usage visualizer that renders nested rectangles sized by actual space. `Windows · macOS · Linux`
- [fclones](https://github.com/pkolaczk/fclones) - A fast duplicate file finder and remover. `Windows · macOS · Linux`
- [SquirrelDisk](https://github.com/adileo/squirreldisk) - A fast, cross-platform disk space analyzer with safe cleanup. `Windows · macOS · Linux`
- [Scaphandre](https://github.com/hubblo-org/scaphandre) - Measures the energy consumption of systems and applications. `Windows · Linux`
- [TreeMap](https://github.com/Prithvi-Web/TreeMap-Disk-Visualizer) - A cross-platform disk space visualizer with charts, treemap views, and file cleanup. `Windows · macOS · Linux`
- [pik](https://github.com/jacek-kurlit/pik) - Interactively find and kill processes from the terminal. `Windows · macOS · Linux`
- [diskwatch](https://github.com/matthart1983/diskwatch) - Read-only disk diagnostics in the terminal: activity, capacity, health and busy files. `Windows · macOS · Linux`
- [ddh](https://github.com/darakian/ddh) - A fast duplicate file finder. `Windows · macOS · Linux`
- [WinAppMigrator](https://github.com/RandyNorthrup/WinAppMigrator) - Moves installed Windows programs to a new PC, even from an old or dead drive. `Windows`
- [Rscoop](https://github.com/AmarBego/Rscoop) - Graphical front end for the Scoop package manager on Windows. `Windows`
- [SpaceKnife](https://github.com/DuskXi/SpaceKnife) - A disk usage analyzer with live treemap and flame graph views. `Windows · macOS · Linux`
- [FlashTester](https://github.com/Dissimilis/FlashTester) - Tests USB drives, SD cards, and disks for fake capacity, data loss, and speed. `Windows · Linux`
- [TMOP](https://github.com/tekikaito/tmop) - A cross-platform task manager and hardware performance monitor for Windows, Linux, and macOS. `Windows · macOS · Linux`
- [Orbit](https://github.com/ziuus/orbit-tui) - A keyboard-driven terminal dashboard for CPU, memory, disk, network and processes. `Windows · macOS · Linux`
- [proc](https://github.com/yazeed/proc-cli) - Finds and manages processes by port, PID, name or path. `Windows · macOS · Linux`
- [SSD Sentinel](https://github.com/yuefdev/ssd-sentinel) - Monitors SSD and HDD health with SMART diagnostics, benchmarks and file recovery. `Windows · Linux`
- [rigtop](https://github.com/akivajp/rigtop) - System monitor for workstations, laptops and NAS, with TUI and GUI. `Windows · macOS · Linux`
- [portview](https://github.com/Mapika/portview) - Lists open ports and the processes behind them, with diagnostics. `Windows · macOS · Linux`
- [cleaner](https://github.com/vyrti/cleaner) - Disk space usage analyzer and cleaner in the style of ncdu. `Windows · macOS · Linux`
- [Ebb](https://github.com/ege-arhan/ebb) - Cross-platform disk cleaner with AI-assisted cleanup plans; it never deletes files without approval. `Windows · macOS · Linux`

### Download Managers

- [OmniGet](https://github.com/tonhowtf/omniget) - Downloader for YouTube, music and online courses with a local MCP server. `Windows · macOS · Linux`
- [Open Video Downloader](https://github.com/jely2002/youtube-dl-gui) - Cross-platform GUI for youtube-dl built with Tauri and Vue. `Windows · macOS · Linux`
- [Prism](https://github.com/FortoGraphy/prism-download-manager) - A cross-platform download manager for Windows, macOS, and Linux. `Windows · macOS · Linux`
- [FluxDown](https://github.com/zerx-lab/FluxDown) - Multi-protocol downloader for HTTP, BitTorrent, ED2K, and streaming. `Windows · macOS · Linux`
- [hydra](https://github.com/ja7ad/hydra) - A multi-source file download engine with resume and retries. `Windows · macOS · Linux`
- [MossDL](https://github.com/alecvs3/MossDL) - A download manager with multi-connection transfers. `Windows · macOS · Linux`
- [Giga Grabber](https://github.com/chanderlud/giga-grabber) - A fast and stable downloader for MEGA links. `Windows · macOS · Linux`
- [ipatool-rs](https://github.com/Kosthi/ipatool-rs) - A TUI and CLI for searching and downloading iOS App Store IPA files. `Windows · macOS · Linux` _(Requires an Apple ID)_
- [Risuko](https://github.com/YueMiyuki/Risuko) - Full-featured download manager with a desktop app and CLI. `Windows · macOS · Linux`
- [Multron Download Manager](https://github.com/Multron-Community/Multron-Download-Manager) - A cross-platform download manager for files, online videos, and torrents. `Windows · macOS · Linux`

### Git, DevOps & Code Search

- [ripgrep](https://github.com/BurntSushi/ripgrep) - A line-oriented recursive search tool that applies regex patterns while respecting gitignore rules. `Windows · macOS · Linux`
- [delta](https://github.com/dandavison/delta) - A syntax-highlighting pager for git, diff and grep output with side-by-side views. `Windows · macOS · Linux`
- [Jujutsu (jj)](https://github.com/jj-vcs/jj) - A Git-compatible version control system with a working-copy-as-commit model and automatic rebasing. `Windows · macOS · Linux`
- [difftastic](https://github.com/Wilfred/difftastic) - A structural diff tool that understands syntax and compares files by their parse trees. `Windows · macOS · Linux`
- [gitui](https://github.com/gitui-org/gitui) - A terminal UI for Git with staging, commits, branches, and diff viewing. `Windows · macOS · Linux`
- [ast-grep](https://github.com/ast-grep/ast-grep) - CLI tool for structural code search, lint and rewriting using AST patterns. `Windows · macOS · Linux`
- [Worktrunk](https://github.com/max-sixty/worktrunk) - A CLI for managing Git worktrees, designed for running AI agents in parallel. `Windows · macOS · Linux`
- [git-cliff](https://github.com/orhun/git-cliff) - Generates changelogs from Git history using conventional commits. `Windows · macOS · Linux`
- [gitoxide](https://github.com/GitoxideLabs/gitoxide) - A pure Rust implementation of Git with the gix and ein command-line tools. `Windows · macOS · Linux`
- [onefetch](https://github.com/o2sh/onefetch) - Shows a summary of a Git repository's project and code stats in the terminal. `Windows · macOS · Linux`
- [ripgrep-all](https://github.com/phiresky/ripgrep-all) - Searches inside PDFs, e-books, Office documents and archives with ripgrep. `Windows · macOS · Linux`
- [prek](https://github.com/j178/prek) - A fast Git hook manager, a drop-in alternative to pre-commit. `Windows · macOS · Linux`
- [gitlogue](https://github.com/unhappychoice/gitlogue) - Replays Git commits as animated typing in the terminal. `Windows · macOS · Linux`
- [tuicr](https://github.com/agavra/tuicr) - A terminal code review tool with Vim keybindings. `Windows · macOS · Linux`
- [GitQL](https://github.com/AmrDeveloper/GQL) - Queries Git repositories with an SQL-like language. `Windows · macOS · Linux`
- [oxker](https://github.com/mrjackwills/oxker) - A terminal UI to view and control Docker containers. `Windows · macOS · Linux`
- [scooter](https://github.com/thomasschafer/scooter) - Interactive find-and-replace across files in the terminal. `Windows · macOS · Linux`
- [JET.Pilot](https://github.com/unxsist/jet-pilot) - A native desktop client for managing Kubernetes clusters and cloud accounts. `Windows · macOS · Linux`
- [gfold](https://github.com/nickgerace/gfold) - Keeps track of the status of many Git repositories at once. `Windows · macOS · Linux`
- [glab-tui](https://github.com/rcieri/glab-tui) - A terminal UI for GitLab and GitHub issues, merge requests and pipelines. `Windows · macOS · Linux` _(Requires glab or gh)_
- [GitDesktop](https://github.com/theBGuy/GitDesktop) - A keyboard-first Git desktop client with pull requests, issues and CI. `Windows · macOS · Linux`
- [sfsu](https://github.com/winpax/sfsu) - Fast command-line implementation of Scoop package manager commands. `Windows`
- [deadbranch](https://github.com/armgabrielyan/deadbranch) - Safely cleans up stale Git branches. `Windows · macOS · Linux`
- [Git Agent](https://github.com/adoin/git-Agent) - A cross-platform native Git client. `Windows · macOS · Linux`
- [ptags](https://github.com/dalance/ptags) - A parallel universal-ctags wrapper for Git repositories. `Windows · macOS` _(Requires universal-ctags)_
- [gitwig](https://github.com/tareqmy/gitwig) - A mouse-drivable Git TUI and multi-repository dashboard. `Windows · macOS · Linux`
- [Dofigen](https://github.com/lenra-io/dofigen) - Generates Dockerfiles from a simplified YAML or JSON description. `Windows · macOS · Linux`
- [Reflex](https://github.com/reflex-search/reflex) - A local, code-aware full-text search engine for codebases. `Windows · macOS · Linux`
- [EasyAlias](https://github.com/hannesgnann-hub/easyalias) - A cross-platform CLI tool for managing command aliases and automating commands. `Windows · macOS · Linux`
- [StoneSVN](https://github.com/firzen/StoneSVN) - A cross-platform SVN client for reviewing changes and managing partial commits. `Windows · macOS · Linux`
- [dowse](https://github.com/HenryZhang-ZHY/dowse) - Search code across many local repositories at once, from desktop or CLI. `Windows · macOS · Linux`
- [GitScry](https://github.com/WodenJay/GitScry) - Turns local Git history into a searchable memory of how a codebase evolved. `Windows · macOS · Linux`

### Code Editors & IDEs

- [Helix](https://github.com/helix-editor/helix) - A modal text editor written in Rust, inspired by Kakoune and Neovim, with built-in LSP and tree-sitter support. `Windows · macOS · Linux`
- [OpenIDEA](https://github.com/l0ng-ai/openidea) - An IntelliJ-style IDE for editing and managing code projects. `Windows · macOS · Linux`
- [Edit](https://github.com/microsoft/edit) - A simple terminal text editor from Microsoft. `Windows · macOS · Linux`
- [Fresh](https://github.com/sinelaw/fresh) - A terminal IDE and text editor that is easy to learn, with a desktop build. `Windows · macOS · Linux`
- [Ox](https://github.com/curlpipe/ox) - A simple but flexible terminal text editor. `Windows · macOS · Linux`
- [SideX](https://github.com/Sidenai/sidex) - A lightweight, cross-platform VS Code alternative. `Windows · macOS · Linux`
- [kibi](https://github.com/ilai-deutel/kibi) - A tiny terminal text editor written in under 1024 lines of code. `Windows · macOS · Linux`
- [Ki Editor](https://github.com/ki-editor/ki-editor) - A multi-cursor modal editor built on syntax-aware selections. `Windows · macOS · Linux`
- [Wu](https://github.com/dstrml/wu) - A fast, lightweight native code editor focused on core editing. `Windows · macOS · Linux`
- [BigText](https://github.com/Erkinbek/bigtext) - An editor and log viewer for multi-gigabyte text, log, CSV and SQL files. `Windows · macOS · Linux`

### Browsers & Link Routing

- [Servo](https://github.com/servo/servo) - An experimental parallel web browser engine with a demo browser. `Windows · macOS · Linux` _(Nightly builds)_
- [Donut Browser](https://github.com/donutbrowser/donutbrowser) - A cross-platform browser for managing isolated profiles and accounts. `Windows · macOS · Linux`
- [servo-fetch](https://github.com/konippi/servo-fetch) - A self-contained browser engine that renders pages and extracts them as Markdown, JSON or screenshots. `Windows · macOS · Linux`
- [Tarn](https://github.com/Quavon-dev/tarn-browser) - A privacy-first, keyboard-driven browser with profiles, tab management, themes, and AI assistance. `Windows · macOS · Linux`
- [LinkUnbound](https://github.com/rgment-dev/Tabear) - A browser picker that routes links by site, app, or browser profile. `Windows · macOS · Linux`
- [MDowser](https://github.com/MDowser/MDowser) - A fast, lightweight, cross-platform browser for Markdown sites over HTTPS and local files, rendered natively without a webview or JavaScript execution. `Windows · macOS · Linux`

### Launchers, Docks & Clipboard

- [Seelen UI](https://github.com/eythaann/Seelen-UI) - Customizable desktop environment for Windows 10/11 with a tiling window manager, dock, toolbar and launcher. `Windows`
- [GlazeWM](https://github.com/glzr-io/glazewm) - A tiling window manager for Windows inspired by i3, configured with YAML. `Windows`
- [EcoPaste](https://github.com/ayangweb/EcoPaste) - A local-first clipboard manager for macOS and Windows. `Windows · macOS`
- [Look](https://github.com/kunkka19xx/look) - Keyboard-first desktop launcher with offline search. `Windows · macOS · Linux`
- [Asyar](https://github.com/Xoshbin/asyar) - Extensible keyboard-driven application launcher with a plugin system, similar to Raycast and Alfred. `Windows · macOS · Linux`
- [RustCast](https://github.com/MystikoLab/rustcast) - Fast launcher for apps, tools, and workflows. `Windows · macOS`
- [Beetroot](https://github.com/mnardit/beetroot-releases) - A clipboard manager with AI transforms, OCR and fuzzy search. `Windows`
- [Wisp](https://github.com/SumirSeth/wisp) - Dock and keyboard launcher that replaces the Windows taskbar, built as a single small native exe. `Windows`
- [Magpie](https://github.com/newdee/magpie) - A Spotlight-style launcher that searches GitHub stars, local files, images and bookmarks. `Windows · macOS · Linux`
- [smabar](https://github.com/PleasePrompto/smabar) - A screen-edge app dock for apps, files, and websites, extendable with plugins. `Windows · macOS · Linux`
- [Dashledge](https://github.com/dgruhin-hrizn/dashledge) - Touch dashboard with live widgets for the CORSAIR XENEON EDGE screen. `Windows · macOS · Linux`
- [Kopi](https://github.com/code-devanshu/kopi) - An open-source clipboard manager for syncing copied content across computers. `Windows · macOS`

### Input, Remote & Device Control

- [RustDesk](https://github.com/rustdesk/rustdesk) - An open-source remote desktop application that works as an alternative to TeamViewer and AnyDesk, with self-hosting support. `Windows · macOS · Linux`
- [OpenLogi](https://github.com/AprilNEA/OpenLogi) - Open-source Logitech mouse configurator for buttons, DPI, and SmartShift. `Windows · macOS · Linux`
- [rgb4all](https://github.com/Ohannesburger/rgb4all) - Multi-vendor PC RGB lighting, fan curve, battery, and wireless peripheral controller daemon (~6 MB RAM) with Home Assistant sync. `Windows · macOS` _(macOS in beta)_
- [kanata](https://github.com/jtroo/kanata) - Cross-platform keyboard remapper with layers, tap-hold and macros configured through a text file. `Windows · macOS · Linux`
- [Rayhunter](https://github.com/EFForg/rayhunter) - Detects cell-site simulators (IMSI catchers) using a supported mobile hotspot; installed from your PC. `Windows · macOS · Linux` _(Requires a supported hotspot)_
- [Lan Mouse](https://github.com/feschber/lan-mouse) - Shares mouse and keyboard between computers over a LAN. `Windows · macOS · Linux`
- [Another](https://github.com/Zfinix/another) - Mirror and control Android phones from your desktop, with an MCP server for AI agents. `Windows · macOS · Linux` _(Windows support experimental)_
- [OpenTypeless](https://github.com/tover0314-w/opentypeless) - A cross-platform desktop tool for global AI voice input. `Windows · macOS · Linux`
- [OBDium](https://github.com/provrb/obdium) - On-board diagnostics software for reading car data through an OBD-II adapter. `Windows · macOS · Linux`
- [kbt](https://github.com/bloznelis/kbt) - A keyboard tester in the terminal. `Windows · macOS · Linux`
- [Glass](https://github.com/Ntarasiuk/glass) - A low-latency remote desktop you control from a browser or iPad. `Windows · macOS · Linux`
- [ComChan](https://github.com/Vaishnav-Sabari-Girish/ComChan) - A minimal serial monitor with a plotter TUI. `Windows · Linux`
- [YAKC](https://github.com/iammodev/YAKC) - Shows keystrokes and mouse clicks on screen for streams and screencasts. `Windows · macOS · Linux`
- [Scope](https://github.com/matheuswhite/scope-rs) - A serial port and RTT monitor TUI with macros and plugins. `Windows · macOS · Linux`
- [MagicInput](https://github.com/betoxf/Magicinput) - A cross-platform keyboard and mouse sharing tool for controlling Mac and Windows PCs. `Windows · macOS · Linux`
- [Clickless](https://github.com/smresponsibilities/clickless) - Keyboard-driven pointer control with nested target grids and Vim-style cursor movement. `Windows · macOS · Linux`
- [HopToDesk](https://gitlab.com/hoptodesk/hoptodesk) - A free remote access platform for connecting to and managing devices. `Windows · macOS · Linux`

### File, Media & Document Tools

- [bat](https://github.com/sharkdp/bat) - A cat clone with syntax highlighting and git integration. `Windows · macOS · Linux`
- [fd](https://github.com/sharkdp/fd) - A fast and user-friendly alternative to the find command. `Windows · macOS · Linux`
- [Yazi](https://github.com/sxyazi/yazi) - A terminal file manager based on async I/O with image preview and plugin support. `Windows · macOS · Linux`
- [Spacedrive](https://github.com/spacedriveapp/spacedrive) - A file explorer built on a virtual distributed filesystem that indexes and manages files across devices and locations. `Windows · macOS · Linux`
- [Arke](https://github.com/Koimsurai/Arke) - A file explorer for Windows built with Rust and GPUI. `Windows`
- [RustyFiles](https://github.com/gelenmedya/rustyfiles) - File manager for Windows and macOS with tabs, dual panes, archives as folders and quick previews. `Windows · macOS`
- [uutils coreutils](https://github.com/uutils/coreutils) - Cross-platform Rust rewrite of the GNU coreutils command-line utilities. `Windows · macOS · Linux`
- [eza](https://github.com/eza-community/eza) - A modern replacement for the ls command with colours, icons and git status integration. `Windows · macOS · Linux`
- [Ruffle](https://github.com/ruffle-rs/ruffle) - An Adobe Flash Player emulator with a desktop application and browser extension. `Windows · macOS · Linux`
- [lsd](https://github.com/lsd-rs/lsd) - A modern ls replacement with colors, icons and tree view. `Windows · macOS · Linux`
- [broot](https://github.com/Canop/broot) - Terminal file manager for navigating directory trees with fuzzy search. `Windows · macOS · Linux`
- [hexyl](https://github.com/sharkdp/hexyl) - A colored command-line hex viewer. `Windows · macOS · Linux`
- [tailspin](https://github.com/bensadeh/tailspin) - Highlights log files for easier reading. `Windows · macOS · Linux`
- [Ludusavi](https://github.com/mtkennerly/ludusavi) - Backup tool for PC game saves with GUI and CLI. `Windows · macOS · Linux`
- [Flying Carpet](https://github.com/spieglt/FlyingCarpet) - File transfer between Android, iOS, Linux, macOS and Windows over ad hoc WiFi without network infrastructure. `Windows · macOS · Linux`
- [Lap](https://github.com/julyx10/lap) - Local photo manager with AI search and media support. `Windows · macOS · Linux`
- [ouch](https://github.com/ouch-org/ouch) - Command-line tool for compressing and decompressing files in many archive formats. `Windows · macOS · Linux`
- [rustic](https://github.com/rustic-rs/rustic) - Fast, encrypted, deduplicated backups, compatible with restic repositories. `Windows · macOS · Linux`
- [mcat](https://github.com/Skardyy/mcat) - Views images, videos, PDFs and Markdown in the terminal. `Windows · macOS · Linux`
- [Elio](https://github.com/elio-fm/elio) - A fast, batteries-included terminal file manager. `Windows · macOS · Linux`
- [Chipmunk](https://github.com/esrlabs/chipmunk) - A log file viewer and analyzer for very large files. `Windows · macOS · Linux`
- [nomino](https://github.com/yaa110/nomino) - A batch file renaming tool using regex, sorting and maps. `Windows · macOS · Linux`
- [fuc](https://github.com/SUPERCILEX/fuc) - Fast parallel replacements for rm and cp (rmz and cpz). `Windows · macOS · Linux`
- [crabz](https://github.com/sstadick/crabz) - A multi-threaded compression and decompression tool, like pigz. `Windows · macOS · Linux`
- [EdenExplorer](https://github.com/mtucciarone/EdenExplorer) - A Windows 11 file explorer written in Rust as a replacement for File Explorer. `Windows`
- [qrtool](https://github.com/sorairolake/qrtool) - Encodes and decodes QR code images from the command line. `Windows · macOS · Linux`
- [Hoard](https://github.com/rleeon/hoard) - Backs up and syncs game saves automatically, with versioned snapshots. `Windows · macOS · Linux`
- [decayfmt](https://github.com/aravpanwar/decayfmt) - An experimental file format whose files corrupt a little every time they are opened. `Windows · macOS · Linux`
- [flipfile](https://github.com/wcksnrdn/flipfile) - A desktop file converter for images, PDFs, Office documents, and media. `Windows · macOS · Linux`
- [Panoply](https://github.com/anzal1/panoply) - An offline file toolkit for PDFs, images, video, audio, OCR, and ID photos. `Windows · macOS · Linux`
- [MetaClean](https://github.com/Moresyl/metaclean) - A local tool that removes private metadata from files before sharing. `Windows · macOS · Linux`

### Command-Line Utilities

- [grex](https://github.com/pemistahl/grex) - Generates regular expressions from example strings. `Windows · macOS · Linux`
- [skim](https://github.com/skim-rs/skim) - A fuzzy finder for the command line, similar to fzf. `Windows · macOS · Linux`
- [pastel](https://github.com/sharkdp/pastel) - Generates, analyzes, converts and manipulates colors from the command line. `Windows · macOS · Linux`
- [television](https://github.com/alexpasmantier/television) - A fast, hackable fuzzy finder for files, text and other sources. `Windows · macOS · Linux`
- [jnv](https://github.com/ynqa/jnv) - An interactive JSON viewer and jq filter editor. `Windows · macOS · Linux`
- [weathr](https://github.com/Veirt/weathr) - A terminal weather app with ASCII animations. `Windows · macOS · Linux`
- [mq](https://github.com/harehare/mq) - A jq-like query language for processing Markdown on the command line. `Windows · macOS · Linux`
- [sig](https://github.com/ynqa/sig) - Interactive grep over streaming input. `Windows · macOS · Linux`
- [hck](https://github.com/sstadick/hck) - A faster, friendlier cut for splitting columns of text. `Windows · macOS · Linux`
- [jsongrep](https://github.com/micahkepe/jsongrep) - A path query tool for JSON, YAML, TOML and other formats. `Windows · macOS · Linux`
- [wthrr](https://github.com/ttytm/wthrr-the-weathercrab) - A weather companion for the terminal. `Windows · macOS · Linux`
- [rust-parallel](https://github.com/aaronriekenberg/rust-parallel) - Runs commands in parallel, like GNU parallel or xargs. `Windows · macOS · Linux`
- [nix-melt](https://github.com/nix-community/nix-melt) - A ranger-like viewer for Nix flake.lock files. `Windows · macOS · Linux`
- [rgx](https://github.com/brevity1swos/rgx) - A terminal regex debugger with real-time matching and three regex engines. `Windows · macOS · Linux`
- [splashboard](https://github.com/unhappychoice/splashboard) - A customizable terminal splash screen shown on shell startup. `Windows · macOS · Linux`
- [uncomment](https://github.com/polylint/uncomment) - Removes comments from code in 300+ languages using tree-sitter. `Windows · macOS · Linux`
- [logu](https://github.com/ynqa/logu) - Extracts patterns from streaming, unstructured log messages. `Windows · macOS · Linux`

### Notes, Tasks & Mail

- [Flectar Mail](https://github.com/flectar/mail) - Offline-first mail, calendar, and contacts client. `Windows · macOS · Linux`
- [VisiGrid](https://github.com/VisiGrid/VisiGrid) - A fast, keyboard-first, local-only spreadsheet with a shared CLI formula engine. `Windows · macOS · Linux`
- [Markview](https://github.com/szdytom/markview) - A fast, native Markdown reader with publication-quality typography that renders math, code and tables without a browser or WebView. `Windows · macOS · Linux`
- [todofy](https://github.com/salarzeidanlou/todofy) - Task manager with smart lists, recurring tasks, Pomodoro, reminders, and tray support. `Windows · macOS · Linux`
- [Folyn](https://github.com/linyimin0812/folyn) - A local-first knowledge workspace supporting markdown, whiteboard, ER diagrams, and plugins. `Windows · macOS`
- [PinkDown](https://github.com/3xian/PinkDown) - A native split-pane Markdown editor and reader with instant startup. `Windows · macOS`
- [Brink](https://github.com/StepanBlaha/Brink) - A screen-edge notch keeping Notion pages and tasks one hover away. `Windows · macOS`
- [DayApp](https://github.com/faraz-35/dayapp) - A native today list with auto-journaling that logs every action you take. `Windows · macOS · Linux`

### Security & Encryption

- [RustScan](https://github.com/bee-san/RustScan) - A fast port scanner that can pipe results into Nmap. `Windows · macOS · Linux`
- [feroxbuster](https://github.com/epi052/feroxbuster) - A fast recursive content discovery tool for web security testing. `Windows · macOS · Linux`
- [rage](https://github.com/str4d/rage) - A simple, modern file encryption tool implementing the age format. `Windows · macOS · Linux`
- [envio](https://github.com/humblepenguinn/envio) - Stores and manages encrypted environment variable profiles. `Windows · macOS · Linux`
- [ssh-vault](https://github.com/ssh-vault/ssh-vault) - Encrypts and decrypts secrets with SSH keys. `Windows · macOS · Linux`
- [rpgp](https://github.com/jzbz/rpgp) - An OpenPGP certificate and key manager built with Sequoia PGP. `Windows · macOS · Linux`
- [Crossfyre](https://github.com/clickswave/crossfyre-toolchain) - Terminal recon and vulnerability scanning tools for subdomains, ports and content. `Windows · macOS · Linux`
- [Raspirus](https://github.com/Raspirus/raspirus) - A lightweight, rules-based malware scanner. `Windows · macOS · Linux`
- [ObserverWard](https://github.com/emo-crab/observer_ward) - Identifies web applications and services by their fingerprints. `Windows · macOS · Linux`
- [rsigma](https://github.com/timescale/rsigma) - A toolkit for Sigma detection rules: parser, linter, evaluator and converter. `Windows · macOS · Linux`
- [masstin](https://github.com/jupyterj0nes/masstin) - Builds a single lateral-movement timeline from logs and forensic images. `Windows · macOS · Linux`
- [ADHammer](https://github.com/icedracon/adhammer) - Assesses Active Directory security, including Tier-0 attack paths. `Windows · macOS · Linux`
- [impacket-rs](https://github.com/nestho/impacket-rs) - A Rust redesign of the Impacket network protocol and Active Directory tools. `Windows · macOS · Linux`
- [Threat Finder](https://github.com/offseq/threat-finder) - Finds CVEs in the services actually running on a host and ranks them by exposure. `Windows · macOS · Linux`
- [sherlock-rs](https://github.com/jonaylor89/sherlock-rs) - Finds social media accounts by username across many sites. `Windows · macOS · Linux`

### Privacy & Misc

- [BongoCat](https://github.com/ayangweb/BongoCat) - Cross-platform interactive desktop pet that reacts to keyboard and mouse input. `Windows · macOS · Linux`
- [Windhawk](https://github.com/ramensoftware/windhawk) - Customization marketplace for Windows with community-made mods for the taskbar, Start menu and File Explorer. `Windows`
- [Beav](https://github.com/Jamailar/Beav) - AI workspace for Xiaohongshu research, asset management, and content creation. `Windows · macOS · Linux`
- [workbuddy-switch](https://github.com/changexbc/workbuddy-switch) - A desktop app for switching WorkBuddy/CodeBuddy accounts, with credit monitoring and auto check-in. `Windows · macOS · Linux`
- [OpenRage](https://github.com/ragetools/openrage) - An open-source resource editor and modding tool for Rockstar games. `Windows · macOS · Linux`
- [404ME](https://github.com/DamienDrash/404me) - A local desktop app and CLI (alpha) that drafts GDPR objection and erasure requests to data brokers and people-search sites, tracks deadlines and prepares reminders and complaints to data protection authorities. `Windows · macOS · Linux`

## Communication

- [Halloy](https://github.com/squidowl/halloy) - An IRC client application written in Rust with an iced-based GUI. `Windows · macOS · Linux`
- [OpenWren](https://github.com/VinceGHER/openwren) - A privacy-first desktop email client for Gmail and IMAP accounts. `Windows · macOS · Linux`
- [Quill](https://github.com/shinycake/quill) - An unofficial Telegram desktop client built with GPUI. `Windows · macOS · Linux`
- [Aster Mail](https://github.com/Aster-Privacy/Aster-Mail) - End-to-end encrypted email client for desktop and web, built with Tauri. `Windows · macOS · Linux`

## Cloud Storage

- [Skykeep](https://github.com/YashwanthKamireddi/Skykeep) - iCloud Notes, Reminders, Calendar, Contacts, Drive and Photos as desktop apps for Linux and Windows. `Windows · macOS · Linux`
- [DriveCraft](https://github.com/fballiano/drivecraft) - Cross-platform app for syncing files across cloud storage services and local folders. `Windows · macOS · Linux`
- [BucketBridge](https://github.com/anupshaw50/BucketBridge) - Desktop client for managing Amazon S3 and compatible storage, transfers, and sync. `Windows · macOS · Linux`

## Database

- [DBX](https://github.com/t8y2/dbx) - A lightweight desktop database client for MySQL, PostgreSQL, SQLite, Redis, MongoDB, DuckDB, SQL Server and other databases, with a built-in AI assistant and MCP server. `Windows · macOS · Linux`
- [Turso](https://github.com/tursodatabase/turso) - An SQLite-compatible SQL database with a command-line shell. `Windows · macOS · Linux`
- [Tabularis](https://github.com/TabularisDB/tabularis) - Open-source desktop SQL workspace with built-in database drivers and plugins. `Windows · macOS · Linux`
- [qsv](https://github.com/dathere/qsv) - A fast command-line toolkit for querying, cleaning and transforming CSV data. `Windows · macOS · Linux`
- [Tabiew](https://github.com/shshemi/tabiew) - A terminal app to view and query CSV, TSV, Parquet and other tabular files with SQL. `Windows · macOS · Linux`
- [Zedis](https://github.com/vicanso/zedis) - A native Redis GUI for browsing and managing large databases. `Windows · macOS · Linux`
- [Tusk](https://github.com/reyzai/ramen) - A fast, keyboard-driven database client for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Locus](https://github.com/sao-coding/locus) - A GPU-rendered database client for MySQL, PostgreSQL, SQLite, Redis and more. `Windows`
- [sabiql](https://github.com/riii111/sabiql) - A Vim-first database TUI for PostgreSQL, MySQL and SQLite with ER diagrams. `Windows · macOS · Linux`
- [SQLKit](https://github.com/geek-fun/sqlkit) - A SQL client and database GUI for 70+ database engines, with an AI assistant. `Windows · macOS · Linux`
- [DuckLocal](https://github.com/JetSquirrel/DuckLocal) - A desktop workspace for querying CSV, Parquet, JSON and Excel files with DuckDB. `Windows · macOS · Linux`
- [scythe](https://github.com/Goldziher/scythe) - Formats, lints and audits SQL files and generates type-safe code from them. `Windows · macOS · Linux`
- [Thoth](https://github.com/anitnilay20/thoth) - Desktop workspace for exploring large JSON/NDJSON files with lazy loading and JSONPath search, loading CSVs, calling REST APIs and querying PostgreSQL and MySQL, extensible with WASM plugins. `Windows · macOS · Linux`
- [DBine](https://github.com/addlayer-io/dbine) - Desktop manager for SQL and NoSQL databases and cloud services. `Windows · macOS · Linux`
- [dbdiff](https://github.com/rekurt/dbdiff) - Schema comparison tool that detects drift and generates reviewable migration SQL. `Windows · macOS · Linux`

## Development

- [Deno](https://github.com/denoland/deno) - A secure runtime for JavaScript and TypeScript with built-in tooling. `Windows · macOS · Linux`
- [Zed](https://github.com/zed-industries/zed) - A high-performance multiplayer code editor built in Rust on the GPUI framework. `Windows · macOS · Linux`
- [uv](https://github.com/astral-sh/uv) - A fast Python package and project manager that replaces pip, virtualenv and related tools. `Windows · macOS · Linux`
- [Pake](https://github.com/tw93/Pake) - A command-line tool that packages any web page into a lightweight desktop app using Tauri. `Windows · macOS · Linux`
- [Ruff](https://github.com/astral-sh/ruff) - A very fast Python linter and code formatter. `Windows · macOS · Linux`
- [Lapce](https://github.com/lapce/lapce) - Lightning-fast and powerful open-source code editor written in pure Rust with GPU acceleration. `Windows · macOS · Linux`
- [mise](https://github.com/jdx/mise) - Manages dev tool versions, environment variables and project tasks. `Windows · macOS · Linux`
- [just](https://github.com/casey/just) - Command runner that executes project recipes defined in a justfile. `Windows · macOS · Linux`
- [Turborepo](https://github.com/vercel/turborepo) - A high-performance build system for JavaScript and TypeScript monorepos. `Windows · macOS · Linux`
- [hyperfine](https://github.com/sharkdp/hyperfine) - Command-line benchmarking tool with statistical analysis over multiple runs. `Windows · macOS · Linux`
- [Biome](https://github.com/biomejs/biome) - A fast formatter and linter for JavaScript, TypeScript, JSON and CSS. `Windows · macOS · Linux`
- [mdBook](https://github.com/rust-lang/mdBook) - Builds online books from Markdown files. `Windows · macOS · Linux`
- [Wasmer](https://github.com/wasmerio/wasmer) - A WebAssembly runtime for running sandboxed apps anywhere. `Windows · macOS · Linux`
- [Kiri](https://github.com/libracoder/kiri) - A cross-platform container runtime that runs Docker images with Docker CLI, Compose, and buildx. `Windows · macOS · Linux`
- [Neovide](https://github.com/neovide/neovide) - A GPU-accelerated graphical front end for Neovim with animations and smooth cursor effects. `Windows · macOS · Linux`
- [Tokei](https://github.com/XAMPPRocky/tokei) - A command-line program that counts lines of code, comments and blanks per language. `Windows · macOS · Linux`
- [PRQL](https://github.com/PRQL/prql) - A pipelined query language that compiles to SQL, with the prqlc compiler CLI. `Windows · macOS · Linux`
- [Foundry](https://github.com/foundry-rs/foundry) - A toolkit for building, testing and deploying Ethereum smart contracts. `Windows · macOS · Linux`
- [pkgx](https://github.com/pkgxdev/pkgx) - Runs any tool on demand without installing it system-wide. `Windows · macOS · Linux`
- [pixi](https://github.com/prefix-dev/pixi) - A cross-platform package and environment manager built on the Conda ecosystem. `Windows · macOS · Linux`
- [watchexec](https://github.com/watchexec/watchexec) - Runs commands in response to file system modifications. `Windows · macOS · Linux`
- [zizmor](https://github.com/zizmorcore/zizmor) - A static analyzer that finds security problems in GitHub Actions workflows. `Windows · macOS · Linux`
- [rustup](https://github.com/rust-lang/rustup) - The official installer and version manager for the Rust toolchain. `Windows · macOS · Linux`
- [mirrord](https://github.com/metalbear-co/mirrord) - Runs a local process as if it were a pod in your Kubernetes cluster. `Windows · macOS · Linux`
- [RustOwl](https://github.com/cordx56/rustowl) - Visualizes ownership and lifetimes in Rust code inside your editor. `Windows · macOS · Linux`
- [Buck2](https://github.com/meta/buck2) - A fast, multi-language build system from Meta. `Windows · macOS · Linux`
- [binsider](https://github.com/orhun/binsider) - Terminal UI for statically and dynamically analyzing ELF binaries. `Windows · macOS · Linux`
- [WSL Dashboard](https://github.com/owu/wsl-dashboard) - Graphical manager to install, list, start, stop, unregister and configure WSL distributions. `Windows`
- [typos](https://github.com/crate-ci/typos) - A source code spell checker with low false positives. `Windows · macOS · Linux`
- [dprint](https://github.com/dprint/dprint) - A pluggable code formatting platform that runs many formatters through one tool. `Windows · macOS · Linux`
- [Athas](https://github.com/athasdev/athas) - Lightweight cross-platform code editor rendered on the GPU with GPUI, with Git support, AI agents and vim keybindings. `Windows · macOS · Linux`
- [dekit (mprocs)](https://github.com/pvolok/dekit) - Runs several commands in parallel and shows each one's output in its own pane. `Windows · macOS · Linux`
- [kondo](https://github.com/tbillington/kondo) - Finds and cleans build artifacts and dependency folders across projects to free disk space. `Windows · macOS · Linux`
- [Markdown Oxide](https://github.com/Feel-ix-343/markdown-oxide) - A language server for Markdown personal knowledge management, compatible with Obsidian-style notes. `Windows · macOS · Linux`
- [dotenv-linter](https://github.com/dotenv-linter/dotenv-linter) - A linter for .env files. `Windows · macOS · Linux`
- [rumdl](https://github.com/rvben/rumdl) - A fast Markdown linter and formatter. `Windows · macOS · Linux`
- [mask](https://github.com/jacobdeichert/mask) - A task runner whose tasks are defined in a Markdown file. `Windows · macOS · Linux`
- [release-plz](https://github.com/release-plz/release-plz) - Automates versioning, changelogs and publishing of Rust crates through release PRs. `Windows · macOS · Linux`
- [version-manager (vmr)](https://github.com/gvcgo/version-manager) - A version manager for many SDKs and languages. `Windows · macOS · Linux`
- [Wu](https://github.com/dstrml/wu) - A lightweight native code editor with built-in AI agents. `Windows · macOS · Linux`
- [run](https://github.com/Esubaalew/run) - A universal runner and REPL for many programming languages. `Windows · macOS · Linux`
- [Andromeda](https://github.com/tryandromeda/andromeda) - A JavaScript and TypeScript runtime built on the Nova engine. `Windows · macOS · Linux`
- [cargo-crap](https://github.com/minikin/cargo-crap) - Finds complex, untested functions by combining complexity and coverage. `Windows · macOS · Linux`
- [Buffrs](https://github.com/helsing-ai/buffrs) - A package manager for Protocol Buffers and gRPC. `Windows · macOS · Linux`
- [GitHalo](https://github.com/chobitsX/githalo) - A desktop Git client for managing repositories, commits, branches, and diffs. `Windows · macOS · Linux`
- [cargo-rdme](https://github.com/orium/cargo-rdme) - Creates a crate's README from its documentation. `Windows · macOS · Linux`
- [lpm](https://github.com/gug007/lpm) - Starts, stops and duplicates local dev projects from a desktop app or CLI. `Windows · macOS · Linux`
- [FluxCode](https://github.com/MuaraAI/FluxCode) - A cross-platform AI code editor with an integrated agent, terminal, and Git tools. `Windows · macOS · Linux`
- [dupehound](https://github.com/Rafaelpta/dupehound) - Detects duplicated code by fingerprinting function bodies. `Windows · macOS · Linux`
- [Code Buster](https://github.com/tool-bunker/code-buster) - An offline static analyzer that reports dead code, cycles, duplication and complexity. `Windows · macOS · Linux`
- [easement](https://github.com/mokevnin/easement) - Enforces declared architecture and component dependencies in polyglot codebases. `Windows · macOS · Linux`
- [Terrarium](https://github.com/terrarium-sh/terrarium) - A portable microVM sandbox for development tools and agents. `Windows · macOS · Linux`
- [IDE TEA](https://github.com/fabiocmazzo/idetea) - A fast, quiet IDE written in pure Rust with iced, built for working side by side with coding agents. `Windows · macOS · Linux`
- [Bebok](https://github.com/henrykbrzoska/bebok) - A local-first AI coding agent with a Rust engine and Tauri desktop app, supporting any LLM provider, MCP, sub-agents, and in-browser verification. `Windows · macOS · Linux`
- [Kagan](https://github.com/kagan-sh/kagan) - An AI-powered IDE with extensible coding agents and AI-built plugins. `Windows · macOS · Linux`
- [TernaryCode](https://github.com/ilhamnadhif/ternarycode) - A native workspace for running multiple AI coding agents (Claude Code, Codex, OpenCode, Antigravity CLI) across projects with hook-backed status alerts and multi-account failover. `Windows · macOS · Linux`

## Finance

- [Wealthfolio](https://github.com/wealthfolio/wealthfolio) - Local-first personal finance app for tracking investments, net worth and spending. `Windows · macOS · Linux`
- [tickrs](https://github.com/tarkah/tickrs) - Shows real-time stock and crypto ticker charts in the terminal. `Windows · macOS · Linux`
- [Longbridge Terminal](https://github.com/longbridge/longbridge-terminal) - A CLI for the Longbridge trading platform with real-time market data, portfolio and trading. `Windows · macOS · Linux`
- [RustFinance](https://github.com/Ashutosh0x/rust-finance) - A trading terminal with multi-exchange data, execution and risk models. `Windows`
- [alphai](https://github.com/makeev/alphai-tui) - A terminal stock dashboard with quotes, charts and news sentiment. `Windows · macOS · Linux`
- [Finoinc](https://github.com/mateusfonsek/finoinc) - A private personal finance app that keeps your data in a local SQLite file. `Windows · macOS · Linux`
- [MythManDay](https://github.com/ljl8086/mythmanday) - A local-first timesheet and billing platform for auditable man-day tracking. `Windows · macOS · Linux`

## Notes & Writing

- [Typst](https://github.com/typst/typst) - A markup-based typesetting system and command-line compiler, intended as an alternative to LaTeX. `Windows · macOS · Linux`
- [Rnote](https://github.com/flxzt/rnote) - A vector-based app for sketching and handwritten notes, made for pen input. `Windows · macOS · Linux`
- [Quiet](https://github.com/s1dashu/quiet-md) - A native notes app with Markdown, databases, whiteboards, and AI agents. `Windows · macOS · Linux`
- [SoloMD](https://github.com/zhitongblog/solomd) - Local-first Markdown editor with a bundled MCP server and bring-your-own-key support for multiple AI providers. `Windows · macOS · Linux`
- [Ferrite](https://github.com/OlaProeis/Ferrite) - Lightweight native text editor for Markdown, JSON, YAML and TOML files, built with egui. `Windows · macOS · Linux`
- [Oleafly](https://github.com/Oleafly/Oleafly) - A collaborative LaTeX and Typst editor with AI agents for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Textus](https://github.com/CatVinci-Studio/Textus) - An AI-assisted next-generation Markdown editor. `Windows · macOS · Linux`
- [Velotype](https://github.com/manyougz/velotype) - A native Markdown editor built with GPUI. `Windows · macOS · Linux`
- [rucola](https://github.com/Linus-Mussmaecher/rucola) - A terminal-based Markdown note manager with links, tags and statistics. `Windows · macOS · Linux`
- [Lockbook](https://github.com/lockbook/lockbook) - End-to-end encrypted notes, documents and drawings. `Windows · macOS · Linux`
- [Knovum](https://github.com/madebyzan/knovum) - Local knowledge base that transcribes recordings, OCRs scans and answers questions with citations to the source page, paragraph or timestamp. `Windows · macOS`
- [Noteriv](https://github.com/thejacedev/Noteriv) - A Markdown note-taking app with wiki-links, a graph view, plugins and Git sync. `Windows · macOS · Linux`
- [Koru](https://github.com/koruworks/mono) - A local-first, open-source workspace for notes, docs and files on macOS and Windows. `Windows · macOS · Linux`
- [Tingo 听过](https://github.com/tancheng33/tingo) - A local Chinese meeting recorder and transcription app with source-linked minutes. `Windows · macOS · Linux`
- [Tisty](https://github.com/rgment-dev/Tisty) - A local knowledge and task manager that shares long-term memory with AI coding agents. `Windows · macOS`
- [Backtickle](https://github.com/masud90/backtickle) - A private Markdown editor with side-by-side writing and reading on macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Rewrite](https://github.com/SamratDuttaOfficial/Rewrite) - An AI editor for rewriting and proofreading Word, LaTeX, and PDF documents. `Windows · macOS · Linux`
- [Ashlr MD](https://github.com/ashlrai/ashlr-md) - An AI-native Markdown app for macOS, Windows, and Linux with free on-device AI. `Windows · macOS · Linux`

## Office

- [OpenECraft](https://github.com/nilres/OpenECraft) - An electrical CAE editor for schematics, reports and 3D panel layouts. `Windows · macOS · Linux`
- [GlideDeck](https://github.com/nirlotan/GlideDeck) - An app for zoomable, infinite-canvas presentations with PowerPoint support. `Windows · macOS`

## Productivity

- [Pomotroid](https://github.com/Splode/pomotroid) - Pomodoro timer with customizable themes and desktop notifications. `Windows · macOS · Linux`
- [kalker](https://github.com/PaddiM8/kalker) - A scientific calculator with math syntax, user-defined functions, complex numbers and calculus. `Windows · macOS · Linux`
- [tuxedo](https://github.com/webstonehq/tuxedo) - A keyboard-driven terminal UI for todo.txt task lists. `Windows · macOS · Linux`
- [kanzo](https://github.com/emanuele-em/kanzo) - A tiny self-hosted kanban board shared by people and AI agents. `Windows · macOS · Linux`
- [CookCLI](https://github.com/cooklang/cookcli) - A command-line recipe manager for Cooklang recipes with a built-in web server. `Windows · macOS · Linux`
- [fend](https://github.com/printfn/fend) - An arbitrary-precision calculator with unit conversion. `Windows · macOS · Linux`
- [Woxi](https://github.com/ad-si/Woxi) - An interpreter for the Wolfram Language, with a notebook-style desktop studio. `Windows · macOS · Linux`
- [bartib](https://github.com/nikolassv/bartib) - A command-line time tracker that logs activities to a plain text file and builds reports. `Windows · macOS · Linux`
- [kwant](https://github.com/alexsergivan/kwant) - A self-hosted platform for coordinating AI agents as an autonomous virtual team. `Windows · macOS · Linux`
- [MyAgents](https://github.com/hAcKlyc/MyAgents) - A local-first workspace for coordinating AI agents and automating tasks across devices. `Windows · macOS`
- [Furtherance](https://github.com/unobserved-io/Furtherance) - A private time tracking app. `Windows · macOS · Linux`
- [Tambourine](https://github.com/kstonekuan/tambourine-voice) - Dictation that types your speech into any app, with AI formatting. `Windows · macOS`
- [Mirador](https://github.com/jchultarsky/mirador) - A terminal dashboard with clocks, calendar, weather, tasks and notes. `Windows · macOS · Linux`
- [try-rs](https://github.com/tassiovirginio/try-rs) - A workspace manager for organizing temporary experiments. `Windows · Linux`
- [rust_kanban](https://github.com/yashs662/rust_kanban) - A kanban board for the terminal. `Windows · macOS · Linux`
- [kanban](https://github.com/kanban-rs/kanban) - A terminal project management tool inspired by lazygit. `Windows`
- [LokalBot](https://github.com/stevyhacker/LokalBot) - Local-first meeting notes, dictation and screen recall without a meeting bot. `Windows · macOS · Linux`
- [Deskfolk](https://github.com/Blackman99/deskfolk) - A desktop workspace for handing off multi-step tasks to AI bots and reviewing their work. `Windows · macOS · Linux` _(Windows preview)_
- [ClickPulse](https://github.com/endNone/ClickPulse) - An offline keyboard and mouse activity tracker with daily stats and live counts. `Windows · macOS · Linux`
- [RestGuard](https://github.com/HansTanzi/RestGuard) - A cross-platform break reminder that enforces rest with system-level overlays. `Windows · macOS · Linux`

## Reading & Research

- [Papr](https://github.com/l0ng-ai/papr) - A native RSS reader with a CLI for AI agents to read, search, and triage feeds. `Windows · macOS · Linux`
- [Saga Reader](https://github.com/sopaco/saga-reader) - An AI-powered reader that collects and summarizes internet news and feeds. `Windows · macOS`
- [hygg](https://github.com/kruseio/hygg) - A minimal, Vim-like terminal document reader. `Windows · macOS · Linux`
- [LightRead 轻阅](https://github.com/yzfly/LightRead) - A local-first ebook and paper reader with library management, reading progress, and annotations. `Windows · macOS · Linux`
- [Comic Commander](https://github.com/krocon/comic-commander-tauri) - A cross-platform comic browser and reader for CBZ, CBR, CB7, CBT, and PDF files. `Windows · macOS · Linux`

## Input Methods

- [Espanso](https://github.com/espanso/espanso) - A cross-platform text expander that replaces typed triggers with configured snippets. `Windows · macOS · Linux`
- [青简 Qingjian](https://github.com/qingjian-team/qingjian) - Cross-platform pinyin input method with inline translations for language learning. `Windows`
- [微明 Glimmer](https://github.com/OpenFabrica/glimmer) - A cross-platform input method. `Windows · macOS · Linux`

## Graphics & Design

- [PhotoCraft](https://github.com/storytold/photocraft) - An image editor for layered graphics and PSD files. `Windows · macOS · Linux`
- [ArtCraft](https://github.com/storytold/artcraft) - A creative app for artists, designers and filmmakers that combines AI image and video tools with a 3D scene editor. `Windows · macOS · Linux`
- [LightCraft](https://github.com/storytold/lightcraft) - A non-destructive photo editor. `Windows · macOS · Linux` _(Windows nightly builds)_
- [VectorCraft](https://github.com/storytold/vectorcraft) - A vector illustration tool. `Windows · macOS · Linux`
- [RapidRAW](https://github.com/CyberTimon/RapidRAW) - Non-destructive, GPU-accelerated RAW image editor. `Windows · macOS · Linux`
- [EffectCraft](https://github.com/storytold/effectcraft) - A motion graphics and compositing tool. `Windows · macOS · Linux` _(Windows nightly builds)_
- [Snow Shot](https://github.com/mg-chao/snow-shot) - A screenshot and screen recording tool with annotation for Windows and macOS. `Windows · macOS · Linux`
- [CADCraft](https://github.com/storytold/cadcraft) - A computer-aided design and drafting application. `Windows · macOS · Linux` _(Windows nightly builds)_
- [VTracer](https://github.com/visioncortex/vtracer) - Converts raster images such as photos and pixel art into SVG vector graphics. `Windows · macOS · Linux`
- [oxipng](https://github.com/oxipng/oxipng) - A multithreaded lossless PNG optimizer. `Windows · macOS · Linux`
- [RAWmakase](https://github.com/pch/rawmakase) - A fast, non-destructive RAW photo developer with Lightroom-style controls. `Windows · macOS · Linux`
- [LocalSR](https://github.com/HerRei/local-upscale) - An offline image and video enhancer for upscaling photos and reducing noise and blur. `Windows · macOS · Linux`
- [AutoShade](https://github.com/skymanbp/autoshade) - An AI-assisted RAW photo developer. `Windows · macOS · Linux`
- [Kiri](https://github.com/yuxino/kiri) - A cross-platform tool for screenshots, annotation, OCR, and region recording. `Windows · macOS · Linux`
- [Darkly](https://github.com/darkly-art/darkly) - A painting and image editor for digital artists. `Windows · macOS · Linux`
- [Papercraft](https://github.com/rodrigorc/papercraft) - Unwraps 3D models so you can build them from paper. `Windows · macOS · Linux`
- [Photon](https://github.com/piedol/photon) - An offline screenshot, annotation, and screen recording tool for macOS and Windows. `Windows · macOS`
- [Lumerist](https://github.com/ziago/Lumerist) - A Lightroom Classic tool for quick photo adjustments using keys and mouse or trackpad gestures. `Windows · macOS`
- [Fotollection](https://github.com/hoangphi01/fotollection) - An offline app that prepares photos for printing: culling, crops to print sizes, date stamps, collage sheets, postcards, RAW develop and LUTs. `Windows · macOS · Linux`

## Video & Audio

- [VoiceStudio](https://github.com/debpalash/VoiceStudio) - Open-source voice cloning, dubbing, transcription, and audiobook creation. `Windows · macOS · Linux`
- [OpenCut](https://github.com/opencut-app/opencut) - An open-source, cross-platform video editor and CapCut alternative. `Windows · macOS · Linux`
- [Nuclear](https://github.com/nukeop/nuclear) - A cross-platform music player for searching, streaming, and organizing music without ads. `Windows · macOS · Linux`
- [Spotifast](https://github.com/crmne/spotifast) - A fast, lightweight native Spotify client using minimal memory. `Windows · macOS · Linux`
- [OpenScreen](https://github.com/getopenscreen/openscreen) - A desktop screen recorder for creating polished product demos and walkthroughs. `Windows · macOS · Linux`
- [Gyroflow](https://github.com/gyroflow/gyroflow) - Video stabilization application that uses gyroscope and accelerometer data from the camera. `Windows · macOS · Linux`
- [BoxPlayer](https://github.com/gaozhangmin/boxplayer) - A cross-platform media library and player for local files, cloud drives, NAS, and media servers. `Windows · macOS · Linux`
- [spotify-player](https://github.com/aome510/spotify-player) - Terminal Spotify player with a TUI and Spotify Connect support. `Windows · macOS · Linux`
- [ytm-rs](https://github.com/grapedjuice/aeri) - Native YouTube Music desktop client written in Rust without Electron, with synced lyrics and themes. `Windows · macOS · Linux`
- [ncspot](https://github.com/hrkfdn/ncspot) - A terminal Spotify client inspired by ncmpc. `Windows · macOS · Linux` _(Requires Spotify Premium)_
- [MovieBox-TUI](https://github.com/mesamirh/MovieBox-Tui) - A terminal interface to find, download, and stream movies, TV shows, and live TV. `Windows · macOS · Linux`
- [Polaris](https://github.com/agersant/polaris) - A self-hosted music streaming server for your own collection. `Windows · Linux`
- [Limusic](https://github.com/SimoHypers/limusic) - A native desktop client for YouTube Music. `Windows · macOS · Linux`
- [Frame](https://github.com/66HEX/frame) - A desktop app for converting video, audio, images, and subtitles with FFmpeg. `Windows · macOS · Linux`
- [termusic](https://github.com/tramhao/termusic) - A terminal music player for local files and podcasts. `Windows · macOS · Linux`
- [spotatui](https://github.com/LargeModGames/spotatui) - A desktop and terminal music player for Spotify, YouTube, local files, Subsonic and radio. `Windows · macOS · Linux`
- [mimi](https://github.com/yuxino/mimi) - Real-time system-audio subtitles and translation for videos, meetings, and games. `Windows · macOS · Linux`
- [PinePods](https://github.com/madeofpendletonwool/PinePods) - A self-hosted podcast manager with desktop clients for playing, downloading and tracking podcasts. `Windows · macOS · Linux`
- [AudioScript 声稿](https://github.com/niyongsheng/AudioScript) - Offline system-audio transcription and translation app with bilingual floating subtitles. `Windows · macOS`
- [Patina](https://github.com/jzbz/patina) - An mpv-based media player with Jellyfin and YouTube clients. `Windows · macOS · Linux`
- [SpeakoFlow](https://github.com/AbhishekBarali/SpeakoFlow) - Cross-platform voice dictation and AI assistant with local meeting transcription. `Windows · macOS · Linux`
- [Synkopa](https://github.com/miskibin/synkopa) - A DAW with an FL Studio-style pattern workflow and piano roll. `Windows · macOS · Linux`
- [openDJ](https://github.com/openwave-studio/opendj) - Open-source DJ and mixing software built with Rust. `Windows · macOS · Linux`
- [Azzurro](https://github.com/jzbz/azzurro) - A controller for BluOS audio players from Bluesound, NAD and PSB. `Windows · macOS · Linux` _(Requires a BluOS player)_
- [Festival](https://github.com/hinto-janai/festival) - A local music player. `Windows · macOS · Linux`
- [NexQ](https://github.com/naxhq/NexQ) - A real-time meeting transcription and AI copilot with a personal knowledge base. `Windows · macOS · Linux`
- [OpenSubs](https://github.com/open-subs/opensubs) - Generates, translates and burns in subtitles locally with Whisper. `Windows`
- [Voltip](https://github.com/sunerpy/voltip) - Push-to-talk dictation for Windows, macOS, Linux and Android with on-device or cloud speech recognition and AI polish. `Windows · macOS · Linux`
- [Frame Player](https://github.com/frameplayer/frame-player) - A video player for local files, links, and torrents, with casting and watch-together. `Windows · macOS`
- [vidmerger](https://github.com/tgotwig/vidmerger) - Merges video and audio files from the command line. `Windows · macOS · Linux` _(Requires FFmpeg)_
- [streamtop](https://github.com/Jorji49/streamtop) - A terminal monitor for live HLS, DASH and IPTV streams. `Windows · macOS · Linux`
- [tubetui](https://github.com/polblancoo/tubetui) - Plays YouTube and local videos and music in the terminal. `Windows · macOS · Linux` _(Requires mpv)_
- [Miniter](https://github.com/mlm-games/Miniter) - A simple non-linear video editor for trimming, joining and keyframes. `Windows · macOS · Linux`
- [mmtc](https://github.com/figsoda/mmtc) - A minimal, configurable terminal client for MPD. `Windows · macOS · Linux` _(Requires MPD)_
- [Glimpse](https://github.com/glimpse-hq/Glimpse) - A privacy-focused voice dictation app that runs entirely on your device. `Windows · macOS`
- [Zenith](https://github.com/tonieninja/zenith-player) - Unofficial YouTube Music desktop player with synced lyrics, a 15-band EQ and offline downloads. `Windows · macOS · Linux`
- [DJI Mic Control](https://github.com/qubik89/MicControl-APP) - A cross-platform desktop app for configuring DJI wireless microphones over USB. `Windows · macOS · Linux`
- [Digisensus Recorder](https://github.com/Digisensus/digisensus-recorder) - A free bot-free call recorder and AI meeting notes app for Mac. `Windows · macOS` _(Windows build in a separate repo)_
- [Sayglyph](https://github.com/DamienDrash/sayglyph) - Local push-to-talk dictation with Whisper and a local LLM for macOS, Windows and Linux, with a CLI and an MCP server. `Windows · macOS · Linux`
- [TypeAloud](https://github.com/hellotaotao/typealoud) - Hold-to-talk dictation for macOS and Windows that transcribes on-device with Qwen3-ASR, including mixed Chinese and English. `Windows · macOS · Linux`
- [VocalCode Community](https://github.com/wudaming00/vocalcode-community) - A local-first dictation and meeting notes tool for Windows and macOS. `Windows · macOS · Linux`

## Games

- [Arnis](https://github.com/louis-e/arnis) - Generates real-world locations in Minecraft from map data. `Windows · macOS · Linux`
- [GitType](https://github.com/unhappychoice/gittype) - A typing game that uses your own source code as practice text. `Windows · macOS · Linux`
- [Zemeroth](https://github.com/ozkriff/zemeroth) - A minimalist 2D turn-based tactical game. `Windows · macOS · Linux`
- [ferium](https://github.com/gorilla-devs/ferium) - A CLI for managing Minecraft mods and modpacks from Modrinth, CurseForge and GitHub. `Windows · macOS · Linux`
- [doukutsu-rs](https://github.com/doukutsu-rs/doukutsu-rs) - A faithful open-source remake of the Cave Story engine. `Windows · macOS · Linux` _(Requires Cave Story game data)_
- [chess-tui](https://github.com/thomas-mauran/chess-tui) - Play chess in the terminal against Stockfish, friends or on Lichess. `Windows · macOS · Linux`
- [Game Save Manager](https://github.com/mcthesw/game-save-manager) - Backs up and restores PC game saves. `Windows`
- [Heronite](https://github.com/RafaelGoulartB/Heronite) - A game launcher that collects Steam, Epic, GOG and emulator games in one library. `Windows · Linux`
- [tetro-tui](https://github.com/Strophox/tetro-tui) - A customizable tetromino-stacking game for the terminal. `Windows · macOS · Linux`
- [Rusted Ruins](https://github.com/garkimasera/rusted-ruins) - An open-world roguelike with pixel art, wilderness and ruins to explore. `Windows · Linux`
- [OpenGMK](https://github.com/OpenGMK/OpenGMK) - A rewrite of the GameMaker Classic engine runners, with extra tooling. `Windows`
- [DirPlayer](https://github.com/igorlira/dirplayer-rs) - A Shockwave Player emulator for running old Director content. `Windows · macOS · Linux`
- [Dust (DS emulator)](https://github.com/kelpsyberry/dust) - A Nintendo DS emulator with debugging features. `Windows · macOS · Linux` _(Requires your own game files)_
- [RustZX](https://github.com/rustzx/rustzx) - A ZX Spectrum emulator. `Windows · macOS · Linux`
- [The Human Box](https://github.com/1homsi/thehumanbox) - A civilization sandbox where tribes invent their own languages, cultures and wars. `Windows · macOS · Linux`
- [Hyperspeedcube](https://github.com/HactarCE/Hyperspeedcube) - A 3D and 4D Rubik's cube simulator. `Windows · macOS · Linux`
- [OpenCombat](https://github.com/buxx/OpenCombat) - A real-time tactical game set in World War II. `Windows · macOS · Linux`
- [Gaia Maker](https://github.com/garkimasera/gaia-maker) - A planet and terraforming simulation game. `Windows · Linux`

## AI & Machine Learning

- [CC Switch](https://github.com/farion1231/cc-switch) - A cross-platform desktop app for managing multiple AI coding assistants. `Windows · macOS · Linux`
- [rtk](https://github.com/rtk-ai/rtk) - A CLI proxy that compresses the output of common dev commands to cut LLM token use. `Windows · macOS · Linux`
- [goose](https://github.com/aaif-goose/goose) - An extensible AI agent that installs, runs, edits and tests code with any LLM, as a desktop app and CLI. `Windows · macOS · Linux`
- [herdr](https://github.com/herdrdev/herdr) - A terminal runtime that runs and organizes coding agents in persistent sessions and workspaces. `Windows · macOS · Linux`
- [Jan](https://github.com/janhq/jan) - A desktop app for running large language models locally and offline, with a chat interface. `Windows · macOS · Linux`
- [OpenHuman](https://github.com/tinyhumansai/openhuman) - An open-source agent harness with local-first memory, orchestration, and workflows. `Windows · macOS · Linux`
- [llmfit](https://github.com/AlexsJones/llmfit) - Finds which AI models and providers run well on your hardware. `Windows · macOS · Linux`
- [Codewhale](https://github.com/codewhale-hq/Codewhale) - A coding agent for the terminal, web and desktop with multi-agent runs, MCP and plugins. `Windows · macOS · Linux`
- [Buzz](https://github.com/block/buzz) - A workspace where humans and agents build together, on a relay you own. `Windows · macOS · Linux`
- [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) - A small, autonomous AI personal assistant runtime with swappable models and tools. `Windows · macOS · Linux`
- [Meetily](https://github.com/Zackriya-Solutions/meetily) - A meeting note taker that records and transcribes meetings on-device with Whisper or Parakeet and supports speaker diarization, without a meeting bot. `Windows · macOS · Linux`
- [Screenpipe](https://github.com/screenpipe/screenpipe) - Continuously records your screen locally and turns it into context for AI agents. `Windows · macOS · Linux`
- [CodeBurn](https://github.com/getagentseal/codeburn) - A local tool for tracking AI coding token usage and cost across 37 agents. `Windows · macOS · Linux`
- [AIChat](https://github.com/sigoden/aichat) - An all-in-one LLM CLI with a shell assistant, chat REPL, RAG, tools and agents for many providers. `Windows · macOS · Linux`
- [PI-Desktop](https://github.com/vastsa/PI-Desktop) - A modular, local-first desktop workspace that unifies projects, agents, models, and workflows. `Windows · macOS · Linux`
- [Vibe](https://github.com/thewh1teagle/vibe) - Offline desktop app that transcribes audio and video to text using Whisper. `Windows · macOS · Linux`
- [Skills Manager](https://github.com/xingkongliang/skills-manager) - A desktop app to manage and sync AI agent skills across Claude Code, Codex, Cursor and other tools. `Windows · macOS · Linux`
- [Forge](https://github.com/tailcallhq/forgecode) - An AI pair programmer in the terminal that works with Claude, GPT, Gemini and 300+ other models. `Windows · macOS · Linux`
- [Koharu](https://github.com/koharu-rs/koharu) - Manga translator that uses local machine-learning models for text detection, OCR, inpainting and translation. `Windows · macOS · Linux`
- [Zeron](https://github.com/zeronsh/zeron) - A local control plane for managing coding agents, with optional multi-device sync. `Windows · macOS · Linux`
- [abtop](https://github.com/graykode/abtop) - An htop-like monitor for AI coding agent sessions, tokens, context window and rate limits. `Windows · macOS · Linux`
- [Litho (deepwiki-rs)](https://github.com/sopaco/deepwiki-rs) - Generates technical documentation and AI-ready context from a codebase. `Windows · macOS`
- [webclaw](https://github.com/0xMassi/webclaw) - Local web scraping and crawling that extracts clean content for LLMs, as CLI, REST API and MCP server. `Windows · macOS · Linux`
- [Wake](https://github.com/iAmCorey/Wake) - A native macOS app for organizing and searching coding agent sessions. `Windows · macOS · Linux` _(Windows beta)_
- [Waku](https://github.com/egoist/waku) - A high-performance native desktop client for managing multiple AI coding agent CLIs. `Windows · macOS · Linux`
- [thClaws](https://github.com/thClaws/thClaws) - An AI agent harness with GUI, CLI, headless and web modes, MCP, skills and agent teams. `Windows · macOS · Linux`
- [ThinkWatch Lite](https://github.com/ThinkWatchProject/ThinkWatch-Lite) - A local AI gateway for model routing, request auditing, key redaction, and tool-call filtering. `Windows · macOS · Linux`
- [ai-usagebar](https://github.com/akitaonrails/ai-usagebar) - A tray and status bar widget that shows usage and credits for Claude, GPT, GLM and OpenRouter plans. `Windows · macOS · Linux`
- [PaperPilot](https://github.com/KrushnaVardhanReddy/PaperPilot) - A local AI copilot for reading and querying documents. `Windows · macOS · Linux`
- [hcom](https://github.com/aannoo/hcom) - Lets AI coding agents in different terminals message, watch and start each other. `Windows · macOS · Linux`
- [Runner](https://github.com/yicheng47/runner) - A native terminal for orchestrating coding agents like Claude Code and Codex in parallel. `Windows · macOS · Linux`
- [Octomind](https://github.com/Muvon/octomind) - An AI coding agent and runtime for the terminal, CI or a daemon, with any model and MCP. `Windows · macOS · Linux`
- [pixtuoid](https://github.com/pixtuoid/pixtuoid) - A pixel-art office that shows your AI coding agents at work. `Windows · macOS · Linux`
- [models](https://github.com/reyamira/models) - A TUI and CLI for browsing AI models, benchmarks, coding agents and provider status. `Windows · macOS · Linux`
- [AI Canvas](https://github.com/Tenney95/AI-Canvas-tauri) - A node-based canvas for creating AI media and organizing project assets. `Windows · macOS`
- [Wenlan](https://github.com/wenlan-app/wenlan) - An open-source, local-first, traceable AI knowledge base for coding agents. `Windows · macOS · Linux`
- [llmserve](https://github.com/AlexsJones/llmserve) - A TUI for serving local LLMs with auto-detected backends. `Windows · macOS · Linux`
- [Metis](https://github.com/Wholiver/metis) - An open-source AI coding agent tool. `Windows · macOS · Linux`
- [mixdog](https://github.com/tribgames/mixdog) - A desktop coding agent where a lead model plans and cheaper models do the work. `Windows · macOS · Linux`
- [uteke](https://github.com/codecoradev/uteke) - An offline long-term memory engine for AI agents, served over MCP. `Windows · macOS · Linux`
- [devo](https://github.com/7df-lab/devo) - A lightweight, model-neutral coding agent in a single binary. `Windows · macOS · Linux`
- [AntiGravity Switch](https://github.com/anglee0323/agy-switch) - A desktop and CLI app for managing Antigravity accounts and quotas. `Windows · macOS · Linux`
- [iphone-cli](https://github.com/HyunSeob/iphone-cli) - Lets AI agents read and operate apps on a real iPhone. `Windows · macOS` _(Requires an iPhone)_
- [Kitter](https://github.com/what1f/kitter) - A lightweight AI skill management tool. `Windows · macOS · Linux`
- [Pi GPUI](https://github.com/bytesbay/pi-gpui) - A native desktop GUI for the pi coding agent. `Windows · macOS · Linux`
- [Rovai](https://github.com/murray17/rovai-ai) - A workspace for teams of coding agents with shared conversations and task delegation. `Windows · macOS · Linux`
- [Terrain](https://github.com/sopaco/terrain) - Manages your engineering environment so a codebase is ready for AI agents. `Windows · macOS`
- [llmtrim](https://github.com/fkiene/llmtrim) - A local proxy that compresses LLM API requests to cut token costs. `Windows · macOS · Linux`
- [socai](https://github.com/socai-io/socai) - A research agent that searches and reads social platforms using your signed-in Chrome. `Windows · macOS`
- [toolport](https://github.com/btsouth/toolport) - Checks the configs, secrets and token usage of every coding agent on your machine. `Windows · macOS · Linux`
- [antiburn](https://github.com/antiburn/antiburn) - Checks AI coding agent sessions for common causes of token burn. `Windows · macOS · Linux`
- [OpenAgentd](https://github.com/lthoangg/OpenAgentd) - A local coding agent desktop app that shows every tool call, diff and command. `Windows · macOS · Linux`
- [Garden Desk](https://github.com/Private-Garden-Labs/garden-desk) - A free desktop agent for local files, with no account, telemetry, or cloud service. `Windows · macOS`
- [toktrack](https://github.com/mag123c/toktrack) - Tracks token usage and cost across AI coding CLIs. `Windows · macOS · Linux`
- [supercov](https://github.com/supercorp-ai/supercov) - Code quality and test coverage reports for coding agents. `Windows · macOS · Linux`
- [TUICommander](https://github.com/sstraus/tuicommander) - A desktop workspace that runs many AI coding agents in parallel on isolated branches. `Windows · macOS · Linux`
- [aisw](https://github.com/burakdede/aisw) - Switches between multiple Claude Code, Codex and Gemini CLI accounts. `Windows · macOS · Linux`
- [swarmy](https://github.com/koorchik/swarmy) - A real-time terminal dashboard for coding agent sessions. `Windows · macOS · Linux`
- [DSH Studio](https://github.com/Moresyl/dsh-studio) - A cross-platform desktop application for working with DeepSeek. `Windows · macOS · Linux`
- [Future OS](https://github.com/futuregene/future-os) - One AI agent across terminal, desktop, mobile and chat apps. `Windows · macOS · Linux`
- [Cowork Forge](https://github.com/sopaco/cowork-forge) - Orchestrates AI agents through the full software development lifecycle. `Windows · macOS`
- [cliproxy-rs](https://github.com/vayungodara/cliproxy-rs) - A local proxy that lets Codex CLI and Claude Code use DeepSeek, GLM, Kimi and others. `Windows · macOS · Linux`
- [runx](https://github.com/runxhq/runx) - A local runtime for agent skills with explicit permissions. `Windows · macOS · Linux`
- [Martty](https://github.com/openma-ai/Martty) - A terminal client for DeepSeek Harness and other ACP-compatible agents. `Windows · macOS · Linux`
- [Codealong](https://github.com/codealong/codealong) - A desktop app for running multiple coding agents in one window. `Windows · macOS · Linux`
- [SynapsCLI](https://github.com/HaseebKhalid1507/SynapsCLI) - A terminal AI agent runtime with parallel subagents. `Windows · macOS · Linux`
- [littleguys](https://github.com/herval/littleguys) - A small open-source Mac app for chatting with your AI agents, WhatsApp-style. `Windows · macOS · Linux`
- [hippoxOS](https://github.com/HippoxHQ/hippoxOS) - AI-native desktop operating system controlled through natural language. `Windows · macOS · Linux`
- [Platypus](https://github.com/pixelsmasher13/platypus) - A local-first notes app for meeting transcription and chatting with documents. `Windows · macOS`
- [Trek](https://github.com/dokyit/Trek) - A native desktop workbench for managing and running AI coding agents in one place. `Windows · macOS · Linux`
- [Unterm](https://github.com/zhitongblog/unterm) - A cross-platform cockpit for running and managing terminal AI agents. `Windows · macOS · Linux`
- [Krill](https://github.com/craftowen/krill) - Run multiple AI coding agents side by side in isolated Git worktrees with persistent sessions. `Windows · macOS`
- [AgentDeck](https://github.com/mantou132/AgentDeck) - A mobile and web ACP client to remotely control Claude Code, Codex, and similar coding agents. `Windows · macOS · Linux`
- [DIYPets](https://github.com/smresponsibilities/diypets) - A desktop pet engine with custom SVG mascots and MCP integration for coding agents. `Windows · macOS · Linux`
- [Evir](https://github.com/z-Zihan/Evir) - A local-first desktop AI agent that works on local projects with visible steps and rollback. `Windows · macOS`
- [Hyperconsciousness](https://github.com/louis030195/hyperconsciousness) - Developer-alpha encrypted, append-only agent memory with a Rust CLI and MCP server, using scoped, expiring grants. `Windows · macOS · Linux`
- [SeshBuddy](https://github.com/huangy7/seshbuddy) - A desktop workbench and session explorer for AI coding agents. `Windows · macOS · Linux`
- [PinkCode](https://github.com/3xian/PinkCode) - A desktop GUI for Grok Build that visualizes tasks, timelines, credits, and tokens. `Windows · macOS · Linux`
- [Even](https://github.com/evenworkspace/even) - A cross-platform desktop workspace for people and AI agents, with a terminal and browser. `Windows · macOS · Linux`
- [Agent Usage](https://github.com/hongshuo-wang/agent-usage-desktop) - A desktop app for local usage, cost, and session analytics across AI coding agents. `Windows · macOS · Linux`
- [Agent Usage Monitor](https://github.com/valenticus/agent-usage-monitor) - A menu bar app for tracking Codex and Claude Code quotas and reset times. `Windows · macOS`
- [Codex Quota Dot](https://github.com/Silvren/codex-quota-dot) - A lightweight floating widget for monitoring Codex CLI/Desktop quota, limits, and reset times. `Windows · macOS`
- [Mimir](https://github.com/currentbits/mimir) - A free app for running your AI assistants via Telegram, Slack, Discord, Signal, or desktop. `Windows · macOS · Linux`
- [JoeBro Desktop](https://github.com/joexk1/JoeBro-Legacy) - A local-first workspace for AI coding agents and local models on Windows and Linux, with shared memory and no account. `Windows · macOS · Linux`
- [Margin](https://github.com/Abulkosim/margin) - Tracks Claude Code and Codex usage limits and reset times in the menu bar or system tray. `Windows · macOS`
- [Claudebar](https://github.com/gautham-v/claudebar) - A cross-platform app for viewing your Claude usage limits. `Windows · macOS`
- [Vagus](https://github.com/versot/Vagus) - A local-first workspace for managing AI coding agents, projects, conversations, and code changes. `Windows · macOS · Linux`
- [AI Agent Launcher](https://github.com/XRSec/AI-Agent-Launcher) - A cross-platform desktop process manager for AI agents and local services. `Windows · macOS · Linux`

## Contributing

Know a Rust app that runs on Windows and is missing? [Suggest an app](https://github.com/shrink-glitch/Awesome-Rust-Apps-for-Windows/issues/new?template=suggest-app.yml) or read [CONTRIBUTING.md](CONTRIBUTING.md). If this list helped you, a star helps others find it.

## Credits & licence

Source lists:

- [jaywcjlove/awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0), the original starting point.
- [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) (CC0 1.0), the source of many command-line tools, developer tools and games.

Thanks to the maintainers and contributors of both lists. This derived list is also released under CC0 1.0.
