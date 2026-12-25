import os
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

with patch.dict(os.environ, DELIVERY_BOT_TOKEN="1:offline"):
    import Delivery as app


class DeliveryTest(unittest.IsolatedAsyncioTestCase):
    async def test_language_selection_and_menu(self):
        user = SimpleNamespace(first_name="Salom", id=7)
        message = SimpleNamespace(from_user=user, answer=AsyncMock(), text="🍽 Menyu")
        await app.start(message)
        keyboard = message.answer.await_args.kwargs["reply_markup"]
        self.assertEqual([b.callback_data for b in keyboard.inline_keyboard[0]], ["uz", "ru", "eng"])
        with patch.object(app.bot, "send_message", new_callable=AsyncMock) as send, \
                patch.object(app.bot, "answer_callback_query", new_callable=AsyncMock) as answer:
            await app.innline_uz(SimpleNamespace(id="test", from_user=user))
            answer.assert_awaited_once_with("test")
            self.assertIs(send.await_args.kwargs["reply_markup"], app.kn.Natija_uz)
            await app.standart(message)
            self.assertIs(send.await_args.kwargs["reply_markup"], app.kn.menu_uz)
