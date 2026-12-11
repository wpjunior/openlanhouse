# OpenLanhouse
GNOME CyberCafé/Lanhouse Manager

This project was written when I was a teenager, nowadays many of project dependencies may be incompatible. It's a project that used to acquire my first python and linux skills, cause that I started my carrer in compute field. 

## Try it today

> **Brought back to life with AI.** For years this code was a memory I could only show in the
> videos below. Making 2011 software run again means digging up a dead operating system, old
> libraries and a long list of small incompatibilities, which is more free time than I ever had
> for it. It only happened because of AI: in one evening, working with
> [Claude Code](https://claude.com/claude-code), the server and the client were running again,
> packaged in containers and published by CI, with almost no change to the original code.

The code is untouched since 2011 (Python 2, PyGTK, GNOME 2), so it runs inside containers built
from Debian 6 "squeeze", the system it was written for. Each container has its own virtual
screen that you open with a VNC viewer. You need [Docker](https://docs.docker.com/get-docker/)
and a VNC viewer (macOS has one built in; on Linux or Windows, Remmina or TigerVNC work).

### 1. Start the server and one client machine

```sh
docker network create openlh

docker run -d --rm --name openlh-server --network openlh -p 127.0.0.1:5900:5900 \
    -v openlh-server-data:/root ghcr.io/wpjunior/openlh-server

docker run -d --rm --name openlh-client --network openlh -p 127.0.0.1:5901:5900 \
    -v openlh-client-data:/root ghcr.io/wpjunior/openlh-client
```

### 2. Open the two screens

| Screen | Address | Password |
| --- | --- | --- |
| Server (the cashier's desk) | `localhost:5900` | `openlh` |
| Client (a customer's computer) | `localhost:5901` | `openlh` |

On macOS: `open vnc://:openlh@localhost:5900` and `open vnc://:openlh@localhost:5901`.

### 3. Play lanhouse

1. **Server:** on the first run it asks for the price per hour. Type one and click *Apply*.
2. **Client:** it asks for the server address. Type `openlh-server` and click *Connect*.
   The screen locks with a login window, like a real lanhouse computer waiting for a customer.
3. **Server:** the client shows up on the *Machines* tab. On the *Users* tab, create a user
   and give them some credit.
4. **Client:** log in with that user. The lock screen goes away, a GNOME 2 desktop appears,
   and a small window counts the time used and the amount to pay.
5. **Server:** watch the machine's time and the user's credit change, then block the machine again.

Settings, the database and the certificates are kept in the `openlh-server-data` and
`openlh-client-data` volumes, so they survive a restart.

### 4. Clean up

```sh
docker stop openlh-server openlh-client
docker network rm openlh
docker volume rm openlh-server-data openlh-client-data   # also erases the saved data
```

### If something goes wrong

- **The window stays blank or the app fails to start on a recent Docker:** add
  `--security-opt seccomp=unconfined` to both `docker run` commands. Newer Docker security
  profiles block a system call that this 2011 system still uses.
- **It feels slow on an Apple Silicon Mac:** the images are 32-bit x86 and run under emulation there.
- **Expect rough edges:** it is 2011 software running without a full desktop session, so some
  things do not work (notification popups on the server, shutdown and reboot actions on the client).

### Build the images yourself

```sh
docker build -f Dockerfile.server -t openlh-server .
docker build -f Dockerfile.client -t openlh-client .
```

Then use `openlh-server` and `openlh-client` in place of the `ghcr.io/wpjunior/...` names above.

## Old Videos
### OpenLanhouse server
[![OpenLanhouse server](http://img.youtube.com/vi/Mz6h7tUrlEY/0.jpg)](https://www.youtube.com/watch?v=Mz6h7tUrlEY "OpenLanhouse server")

### OpenLanhouse client
[![OpenLanhouse client](http://img.youtube.com/vi/ERnf-wP_7h0/0.jpg)](https://www.youtube.com/watch?v=ERnf-wP_7h0 "OpenLanhouse client")
