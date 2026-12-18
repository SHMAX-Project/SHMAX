# SHMAX on ODROID-XU4

[Русский](../ru/odroid-xu4-armv7.md) · [All guides](README.md)

The ARMv7 (`armhf`) build is experimental. Testing on a physical ODROID-XU4 is incomplete. For a regular installation use [Debian 13 amd64](installation.md), the architecture supported by the one-line installer.

When testing Debian 13 or Armbian on the ODROID-XU4, plan for 2 GiB of RAM. Keep an eye on queue size and allow time for Pillow and its dependencies to compile.

| Stage | Packages |
| --- | --- |
| Build | `zlib1g-dev`, `libjpeg62-turbo-dev`, `libpng-dev`, `libtiff-dev`, `libwebp-dev`, `libfreetype6-dev`, `liblcms2-dev` |
| Runtime | `libjpeg62-turbo`, `libpng16-16t64`, `libtiff6`, `libwebp7`, `libfreetype6`, `liblcms2-2`, `zlib1g` |

Review the proposed removal list before using `apt autoremove` on Armbian. It may include packages SHMAX still needs.
