# Advanced: Authenticate (Multi-User Setup)

Source: https://docs.khoj.dev/advanced/authentication  
Archived: 2025-09-11T20:07:02-04:00  
Method: Firecrawl (onlyMainContent=true, formats=["markdown"], waitFor=1000, removeBase64Images=true)

---

## Scraped Content

[Skip to main content](https://docs.khoj.dev/advanced/authentication/#__docusaurus_skipToContent_fallback)

On this page

By default, most of the instructions for self-hosting Khoj assume a single user, and so the default configuration is to run in anonymous mode. However, if you want to enable authentication, you can do so either with with [Magic Links](https://docs.khoj.dev/advanced/authentication/#using-magic-links) or [Google OAuth](https://docs.khoj.dev/advanced/authentication/#using-google-oauth) as shown below. This can be helpful to make Khoj securely accessible to you and your team.

Note

Remove the `--anonymous-mode` flag from your khoj start up command or docker-compose file to enable authentication.

## Using Magic Links [​](https://docs.khoj.dev/advanced/authentication/#using-magic-links "Direct link to Using Magic Links")

The most secure way to do this is to integrate with [Resend](https://resend.com/).

1. Setup your account at [https://resend.com](https://resend.com/)
2. Set an environment variable for `RESEND_API_KEY`. You can get your API key [here](https://resend.com/api-keys).
3. Set an environment variable for `RESEND_EMAIL`. This is the email address that will show up in your `from` field when sending magic links.

This will allow you to automatically send sign-in links to users who want to log in.

It's still possible to use the magic links feature without Resend, but you'll need to manually send the magic links to users who want to log in.

## Manually sending magic links [​](https://docs.khoj.dev/advanced/authentication/#manually-sending-magic-links "Direct link to Manually sending magic links")

1. The user will have to enter their email address in the login page at [http://localhost:42110/login](http://localhost:42110/login).

They'll click `Get Login Link`. Without the Resend API key, this will just create an unverified account for them in the backend

![Magic link login form](https://docs.khoj.dev/img/magic_link.png)

2. You can get their magic link using the admin panel

Go to the [admin panel](http://localhost:42110/server/admin/database/khojuser/). You'll see a list of users. Search for the user you want to send a magic link to. Tick the checkbox next to their row, and use the action drop down at the top to 'Get email login URL'. This will generate a magic link that you can send to the user, which will appear at the top of the admin interface.

| Get email login URL | Retrieved login URL |
| --- | --- |
| ![Get user magic sign in link](https://docs.khoj.dev/img/admin_get_emali_login.png) | ![Successfully retrieved a login URL](https://docs.khoj.dev/img/admin_successful_login_url.png) |

3. Send the magic link to the user. They can click on it to log in.

Once they click on the link, they'll automatically be logged in. They'll have to repeat this process for every new device they want to log in from, but they shouldn't have to repeat it on the same device.

A given magic link can only be used once. If the user tries to use it again, they'll be redirected to the login page to get a new magic link.

## Using Google OAuth [​](https://docs.khoj.dev/advanced/authentication/#using-google-oauth "Direct link to Using Google OAuth")

For this method, you'll need to use the prod version of the Khoj package. You can install it as below:

- Docker
- Pip

Update your `docker-compose.yml` to use the prod image

```codeBlockLines_e6Vv
image: ghcr.io/khoj-ai/khoj-cloud:latest
```

To set up your self-hosted Khoj with Google Auth, you need to create a project in the Google Cloud Console and enable the Google Auth API.

To implement this, you'll need to:

1. [Create authorization credentials](https://developers.google.com/identity/sign-in/web/sign-in) for your application.

2. Open your [Google cloud console](https://console.developers.google.com/apis/credentials) and create a configuration like below for the relevant `OAuth 2.0 Client IDs` project:
![Google auth login project settings](https://github.com/khoj-ai/khoj/assets/65192171/9bcbf6f4-197d-4d0c-973a-c10b1331c892)

3. Configure these environment variables: `GOOGLE_CLIENT_SECRET`, and `GOOGLE_CLIENT_ID`. You can find these values in the Google cloud console, in the same place where you configured the authorized origins and redirect URIs.

That's it! That should be all you have to do. Now, when you reload Khoj without `--anonymous-mode`, you should be able to use your Google account to sign in.

- [Using Magic Links](https://docs.khoj.dev/advanced/authentication/#using-magic-links)
- [Manually sending magic links](https://docs.khoj.dev/advanced/authentication/#manually-sending-magic-links)
- [Using Google OAuth](https://docs.khoj.dev/advanced/authentication/#using-google-oauth)

Chatwoot

We are away at the moment

We will be back as soon as possible

Start Conversation

[![Chatwoot](https://app.chatwoot.com/brand-assets/logo_thumbnail.svg)Powered by Chatwoot](https://www.chatwoot.com/?utm_source=docs.khoj.dev&utm_medium=widget&utm_campaign=branding)
