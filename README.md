# Simple Delivery Bot

An early Telegram prototype for browsing a food delivery menu in Uzbek, Russian and English. I used Python and aiogram to learn how inline language choices and reply keyboards fit together.

**O‘zbekcha** · `/start` buyrug‘ini yuboring, o‘zbek tilini tanlang va **Menyu** tugmasini bosing. Taomlar bo‘limlari ochiladi.

## Try the menu

| In Telegram | What happens |
| --- | --- |
| Send `/start` or `/restart` | Choose one of three languages. |
| Choose Uzbek and tap **Menyu** | Browse categories including pizza, drinks and burgers. |
| Open settings | Switch languages or return to the main menu. |

The prototype covers menu navigation. Checkout, payment and dispatch are outside its scope. The keyboards include optional contact and location buttons. You can try the menu without sharing either. Use sample data for testing. Photo uploads are saved locally in `downloads/`.

## Run locally

Use Python 3.11 in the repository root.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In PowerShell, activate with `.\.venv\Scripts\Activate.ps1` in place of the `source` command.

Create a bot through [BotFather](https://t.me/BotFather) and set `DELIVERY_BOT_TOKEN` in the process environment using your secret manager. Keep the token out of source files.

```sh
python Delivery.py
```

Run `python -m unittest -v` to test the Uzbek menu flow offline. [Delivery.py](Delivery.py) handles commands and callbacks. [buttons.py](buttons.py) defines the keyboards.

[My project timeline](https://abdulbosit1215.github.io/#about) · [GitHub Discussions](https://github.com/Abdulbosit1215/abdulbosit1215.github.io/discussions/3)
