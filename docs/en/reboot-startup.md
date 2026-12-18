# Dashboard access after a reboot

[Русский](../ru/reboot-startup.md) · [All guides](README.md)

On Debian 13, Docker sometimes started the container before the host had its LAN address. The first attempt failed with `cannot assign requested address` and exit code 128. A manual restart could then show a healthy container with no published port.

## What to check

```bash
sudo systemctl status shmax-boot.service shmax-hostd.service --no-pager
sudo docker port shmax-web-1
sudo journalctl -u shmax-boot.service -n 50 --no-pager
```

Compare the address and port with `SHMAX_BIND_ADDR` and `SHMAX_PORT` in `/opt/shmax/.env`. If the address changed, use a DHCP reservation or a static address. Keep the dashboard bound to the intended interface.

## How startup works

Once Docker is running and `shmax-hostd.service` has created its socket, `shmax-boot.service` reads the address and port without executing shell commands from the environment file. The script `/opt/shmax/boot/shmax-boot.sh` waits for the address to appear on the interface. The system can reach `network-online.target` before that happens.

If the container is down or the port mapping is wrong, the service recreates the container with its data intact. It checks `docker port`, then requests `/health/ready` at the host address. For a binding of `0.0.0.0`, it checks `127.0.0.1`. The wait has a time limit. On failure, systemd retries after a pause.

You can open the local dashboard without Internet access. Once MAX and Telegram reconnect, [test a conversation](quick-start.md).
