# Verifies a webhook from PaymentHood (Standard Webhooks): webhook-signature holds one or more
# "v1,<base64>" entries, each the HMAC-SHA256 of "<webhook-id>.<webhook-timestamp>.<body>" made with
# the shop's signing secret, from the console's Shops page. Python 3, no packages.
import base64
import hashlib
import hmac
import time

# how far the webhook's time may be from this server's clock, either way
TOLERANCE_SECONDS = 5 * 60


def verify_paymenthood_webhook(secret, headers, raw_body, now=None):
    """headers: a mapping of the request's headers by lowercase name (Flask's and Django's
    request.headers find any case). raw_body: the body as bytes, exactly as it arrived."""
    msg_id = headers.get("webhook-id")
    timestamp = headers.get("webhook-timestamp") or ""
    signatures = headers.get("webhook-signature")
    if not msg_id or not signatures or not (timestamp.isascii() and timestamp.isdigit()):
        return False

    # an old timestamp is a replay of a webhook someone kept
    now = int(time.time()) if now is None else now
    if abs(now - int(timestamp)) > TOLERANCE_SECONDS:
        return False

    key = base64.b64decode(secret.removeprefix("whsec_"))
    signed = f"{msg_id}.{timestamp}.".encode() + raw_body
    expected = base64.b64encode(hmac.new(key, signed, hashlib.sha256).digest())

    # one entry per signing secret, separated by spaces: any one that matches is enough
    valid = False
    for entry in signatures.split(" "):
        version, _, value = entry.partition(",")
        if version == "v1" and hmac.compare_digest(value.encode(), expected):
            valid = True

    return valid
