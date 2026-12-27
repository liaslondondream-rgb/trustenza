"""Run: python3 -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "scam-check", "scripts"))
from check import check_iban, check_link  # noqa: E402

BAD = [
    "royalmail.parcel-fee.example",
    "https://royalmail.com.parcel-fee.example/pay",
    "https://paypa1.com/login",
    "https://arnazon-security.com",
    "http://hmrc-refund.com/claim",
    "https://secure-hsbc-login.com",
    "https://google.com@evil.example/login",
    "http://192.168.10.5/bank",
    "https://p\u0430ypal.com",
    "hxxps://evri-redelivery[.]com/track",
    "https://netfilx.com",
    "https://apple-id-verify.com",
    "https://files.example.com/bank.apk",
    "https://bancatransilvania-login.com",
    "https://revolut-verify.xyz",
    "https://paypal.pages.dev/",
    "https://netflix-login.vercel.app/",
]
# Genuine addresses: none of these may be called high risk.
GOOD = [
    "https://www.royalmail.com/track-your-item",
    "https://www.gov.uk/pay-self-assessment-tax-bill",
    "https://www.tax.service.gov.uk/account",
    "https://www.booking.com/hotel/gb/example.html",
    "https://www.amazon.co.uk/dp/B000000000",
    "https://accounts.google.com/signin",
    "https://www.reportfraud.police.uk/",
    "https://pnrisc.dnsc.ro/",
    "https://www.applebees.com",
    "https://pineapple-recipes.com",
    "https://otherwise.com",
    "https://www.startups.co.uk",
    "https://www.nhs.uk/conditions/",
    "https://en.wikipedia.org/wiki/Fraud",
    "https://trustenza.co.uk",
    "https://www.amazon.pl/",
    "https://www.google.com.ar/",
    "https://lh3.googleusercontent.com/a/photo",
    "https://login.microsoftonline.com/common",
    "https://www.facebookmail.com",
    "https://qcloud.com/",
    "https://revolutiongolf.com/",
    "https://pages.github.com/",
    "https://steamcommunity.com/id/example",
    "https://outlook.live.com/mail/0/",
    "https://www.ledger-enquirer.com/news/",
    "https://www.paypal.com/signin?returnUri=https://www.paypal.com/home",
]


class Links(unittest.TestCase):
    def test_bad(self):
        for url in BAD:
            with self.subTest(url):
                self.assertEqual(check_link(url)["risk"], "high")

    def test_good(self):
        for url in GOOD:
            with self.subTest(url):
                self.assertNotEqual(check_link(url)["risk"], "high")

    def test_shortened(self):
        self.assertEqual(check_link("https://bit.ly/3abc")["risk"], "medium")

    def test_real_site(self):
        self.assertEqual(check_link("https://a.b.example.co.uk/x")["real_site"], "example.co.uk")

    def test_shared_endings(self):
        self.assertEqual(check_link("https://roblox.com.example.ss/x")["real_site"], "example.ss")
        self.assertEqual(check_link("https://www.roblox.com.ss/x")["real_site"], "roblox.com.ss")
        self.assertEqual(check_link("https://www.roblox.com.ss/x")["risk"], "medium")

    def test_open_hosting(self):
        result = check_link("https://some-page.pages.dev/form")
        self.assertEqual((result["real_site"], result["risk"]), ("some-page.pages.dev", "medium"))
        self.assertEqual(check_link("https://sites.google.com/view/x")["risk"], "medium")

    def test_more_warnings(self):
        for url in ("https://goo.su/aB3x", "https://zz9.lu/4aBcd", "https://account-verify.com/",
                    "https://shop.example.com/login-check.html", "https://www.pay-124-198-132-135.example.net/"):
            with self.subTest(url):
                self.assertEqual(check_link(url)["risk"], "medium")

    def test_ordinary_paths(self):
        for url in ("https://t.me/TrustEnza1", "https://www.gov.uk/log-in-register-hmrc-online-services",
                    "https://www.bbc.co.uk/news/technology-12345678", "https://github.com/login",
                    "https://www.emag.ro/user/login", "https://news.example.org/paypal/",
                    "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "https://ghiseul.ro/ghiseul/public"):
            with self.subTest(url):
                self.assertIn(check_link(url)["risk"], ("none_found", "low"))

    def test_garbage(self):
        for text in ("", "hello", "https://", "http://[bad"):
            with self.subTest(text):
                self.assertIn("error", check_link(text))


class Ibans(unittest.TestCase):
    def test_valid(self):
        for iban in ("GB82 WEST 1234 5698 7654 32", "DE89370400440532013000",
                     "RO49AAAA1B31007593840000", "MD24AG000225100013104168"):
            with self.subTest(iban):
                self.assertTrue(check_iban(iban)["valid_format"])

    def test_invalid(self):
        for iban in ("GB82 WEST 1234 5698 7654 33", "RO49AAAA1B3100759384000", "nonsense"):
            with self.subTest(iban):
                self.assertFalse(check_iban(iban)["valid_format"])


if __name__ == "__main__":
    unittest.main()
