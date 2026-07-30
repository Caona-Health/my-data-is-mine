# My Data Is Mine

**Everything you need to secure and make use of your own health data.**

Dear wonderful human being,

being curious is good. And your curiosity is exactly what this project needs, because cycle tracker apps and wearables know a lot about you: your menstrual cycle, your symptoms, your sleep, your heart rate, your moods. That knowledge is valuable, and right now it usually lives on someone else's servers. Apps get discontinued, accounts get lost, companies change their terms. When that happens, years of your own history can disappear.

If you live in the EU or EEA, the law is on your side. The General Data Protection Regulation (GDPR) gives you the right to receive a copy of all personal data a company holds about you, free of charge, in a machine-readable format. You do not need a lawyer or a reason. You just need to ask.

This project gives you everything you need to do that, explained step by step, with no technical knowledge required.

## How it works

1. **Find your app or wearable** in the [guides](guides/) folder. Each guide tells you exactly how to get your data out of that specific service.
2. **Follow the steps in the guide.** Many services let you download your data directly from the app or website. Where that is not possible, you send one short email. A ready-to-use template is in [templates/gdpr-request-email.md](templates/gdpr-request-email.md).
3. **Store the export somewhere safe.** Your own computer, an external drive, or a private cloud folder. This file is your history. Keep it.
4. **Optionally, make it readable.** Exports often arrive as technical files (JSON, XML). The [scripts](scripts/) folder contains small converter tools that turn them into simple tables you can open in Excel or LibreOffice.

## Supported apps and wearables

**Cycle tracker apps**

- [Clue](guides/apps/clue.md)
- [Flo](guides/apps/flo.md)
- [Hormona](guides/apps/hormona.md)
- [Cycles](guides/apps/cycles.md)
- [Natural Cycles](guides/apps/natural-cycles.md)

**Wearables and health platforms**

- [Apple Health and Apple Watch](guides/wearables/apple-health.md)
- [Fitbit](guides/wearables/fitbit.md)
- [Garmin](guides/wearables/garmin.md)
- [Oura Ring](guides/wearables/oura.md)
- [Whoop](guides/wearables/whoop.md)
- [Samsung Health](guides/wearables/samsung-health.md)

Your app or device is not listed? The [email template](templates/gdpr-request-email.md) works for any service that has your data. Find their privacy contact address (see the tips below) and send the request.

## Roadmap

This project grows in three steps:

1. **Preserve your data** (you are here). Guides and templates to get your data out of every major cycle tracker and wearable, and keep it safe.
2. **Make it readable** (started). Converter scripts that turn raw exports into clean, simple tables. The first converter, for Flo, is in [scripts/flo](scripts/flo/). More will follow.
3. **See your story** (planned). A visualization that runs locally in your browser, combines your data from different sources, and shows you your own patterns. Your data never leaves your device.

## Tips and troubleshooting

**How to find the recipient email of the app or wearable?**

1. Open the company website and look for "Privacy Policy", or simply google the app name plus "data privacy".
2. Search the page (CTRL + F) for the @ character.
3. Copy the email address. It is often dpo@, privacy@, hello@ or support@.

**How to find your user account mail address?**

1. Open the app and go to "Settings" or "Profile". Your registered email or phone number should be displayed there.
2. If you cannot find it, refer to the welcome or verification email you received when registering with the app.
3. If you have used Apple's "Hide My Email" feature: open iPhone Settings, tap your Apple ID at the top, choose "Sign-In & Security", then "Hide My Email". Find the app in the list to see the unique email address assigned by Apple.

**You have forgotten your password or cannot access your account?**

There is usually a "Forgot Password" option on the app's login page. Follow the prompts to recover or reset your password. GDPR requests must come from the email address linked to your account, so recover access first.

**The company does not answer?**

Companies must respond to a GDPR request within one month. If you get no answer, send a short reminder referring to your first email. If they still do not respond, you can complain to your national data protection authority. It is free.

## Contributing

Found an outdated contact address, a new export option, or an app that should be covered? Contributions are very welcome. Open an issue or a pull request.

---

If you face any challenges, please don't hesitate to reach out.

With love,

Bea from Caona

P.S. This currently works inside the EU and EEA thanks to GDPR (the UK has a nearly identical law). Many companies honor data requests from customers elsewhere too, so it is always worth asking.
