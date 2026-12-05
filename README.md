# 🎙️ VOMic
Turn your phone to act as a microphone source. Exclusive for pipewire or
pulseaudio users.


> [!IMPORTANT]
> This program depends on the `pactl` command-line utility. Which should be
> available in all systems that are using the pipewire/pulseaudio sound servers.


## Table of Contents

- [Installation](#installation)
  - [Server (Linux workstation)](#serverlinux-workstation)
  - [Client (Android)](#clientandroid)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)


## Installation
The program works in a client-server model. We start by setting up the server
side, which is our Linux workstation.

### Server(Linux workstation)

#### Method #1: The Python script (simplest)
Considering you have a Python interpreter already installed, you can use our Python
script which installs the program on your machine:
```
curl -fsSL https://github.com/layer8co/VOMic/raw/refs/heads/main/go/installer/main.py | python
```
The script adheres to *XDG Specification*, so it tries to install the command in
the `$PATH/.local/bin` directory.


#### Method #2: The go toolchain
Use the `go` toolchain to install the latest binary, Using the command below:
```bash
go install github.com/Layer8Collective/vomic/cmd@latest
```

### Client(Android)
Download and install the Android app from [Github releases](https://github.com/layer8co/VOMic/releases)

## Usage

Run the binary. You can also change some options by providing the command-line arguments:
```bash
$ vomic -h
  -c int
        Control Port that is used in handshaking and connection-tracking process. (default 8125)
  -m int
        Media Port that is used for audio transfership. (default 16001)

$ vomic

INFO: 2026/01/04 12:11:32 🎤 VO-MIC Listening on TCP network:  [::]:8125
INFO: 2026/01/04 12:11:32 Waiting for new connection...
```

Then, on the android side, use your computer's IP and app's Control-Port to initiate the
connection. An succesful connection will reflected on the desktop app's logs.

After that, The `VO-Mic` input-source should be available to use in your system.

## Troubleshooting

[Submit an issue](https://github.com/layer8co/VOMic/issues)

### Well, looks like i can't connect.

Are both devices connected to the same network? You devices must be able to
reach to each other. A simple `ping` request must suffice for making sure of
this.

## FAQ

### Cant we change the volume somehow through the android app?
No. This would be easily achived using tools like `pavucontrol`.

### What about noise cancellation, echo suppression and ....?
This would be achived using application level tools. E.g Discord's krisp


