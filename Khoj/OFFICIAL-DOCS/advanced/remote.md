# Advanced: Remote Access

Source: https://docs.khoj.dev/advanced/remote  
Archived: 2025-09-11T20:19:58-04:00  
Method: Firecrawl (onlyMainContent=true, formats=["markdown"], waitFor=1200, removeBase64Images=true)

---

## Scraped Content

[Skip to main content](https://docs.khoj.dev/advanced/remote/#__docusaurus_skipToContent_fallback)

By default self-hosted Khoj is only accessible on the machine it is running. To securely access it from a remote machine:

- Set the `KHOJ_DOMAIN` environment variable to your remotely accessible ip or domain via shell or docker-compose.yml.  
  Examples: `KHOJ_DOMAIN=my.khoj-domain.com`, `KHOJ_DOMAIN=192.168.0.4`.
- Ensure the Khoj Admin password and `KHOJ_DJANGO_SECRET_KEY` environment variable are securely set.
- Setup [Authentication](https://docs.khoj.dev/advanced/authentication).
- Open access to the Khoj port (default: 42110) from your OS and Network firewall.

### Use HTTPS certificate

To expose Khoj on a custom domain over the public internet, use of an SSL certificate is strongly recommended. You can use [Let's Encrypt](https://letsencrypt.org/) to get a free SSL certificate for your domain.

To disable HTTPS, set the `KHOJ_NO_HTTPS` environment variable to `True`. This can be useful if Khoj is only accessible behind a secure, private network.

### Try Tailscale

You can use [Tailscale](https://tailscale.com/) for easy, secure access to your self-hosted Khoj over the network.

1. Set `KHOJ_DOMAIN` to your machines [tailscale ip](https://tailscale.com/kb/1452/connect-to-devices#identify-your-devices) or [fqdn on tailnet](https://tailscale.com/kb/1081/magicdns#fully-qualified-domain-names-vs-machine-names). E.g `KHOJ_DOMAIN=100.4.2.0` or `KHOJ_DOMAIN=khoj.tailfe8c.ts.net`
2. Access Khoj by opening `http://tailscale-ip-of-server:42110` or `http://fqdn-of-server:42110` from any device on your tailscale network

Chatwoot

We are away at the moment

We will be back as soon as possible

Start Conversation

[![Chatwoot](https://app.chatwoot.com/brand-assets/logo_thumbnail.svg)Powered by Chatwoot](https://www.chatwoot.com/?utm_source=docs.khoj.dev&utm_medium=widget&utm_campaign=branding)
