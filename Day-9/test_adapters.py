from unittest.mock import patch
import tools

def test_sheet_failure_falls_back():
    order = dict(name="Test", item="plum cake", qty=2, date="24 Dec", eggless=True, total=1000)
    with patch("gspread.service_account", side_effect=RuntimeError("offline")), patch.object(tools, "save_order_csv") as backup:
        tools.save_order(order)
        backup.assert_called_once_with(order)

def test_email_failure_is_nonfatal():
    with patch.dict("os.environ", {"GMAIL_ADDRESS":"test@example.com", "GMAIL_APP_PASSWORD":"dummy"}), patch("tools.smtplib.SMTP_SSL", side_effect=OSError("offline")):
        assert tools.send_email("owner@example.com", "Invoice", "Test") is False
