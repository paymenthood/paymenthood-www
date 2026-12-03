<?php
// Verifies a webhook from PaymentHood (Standard Webhooks): webhook-signature holds one or more
// "v1,<base64>" entries, each the HMAC-SHA256 of "<webhook-id>.<webhook-timestamp>.<body>" made with
// the shop's signing secret, from the console's Shops page. PHP 8, no packages.

// How far the webhook's time may be from this server's clock, either way, in seconds.
const PAYMENTHOOD_TOLERANCE_SECONDS = 300;

/**
 * @param string      $secret     The shop's signing secret, whsec_..., from the console's Shops page.
 * @param string|null $id         The webhook-id header: $_SERVER['HTTP_WEBHOOK_ID'].
 * @param string|null $timestamp  The webhook-timestamp header: $_SERVER['HTTP_WEBHOOK_TIMESTAMP'].
 * @param string|null $signatures The webhook-signature header: $_SERVER['HTTP_WEBHOOK_SIGNATURE'].
 * @param string      $rawBody    The body exactly as it arrived: file_get_contents('php://input').
 */
function paymenthood_verify_webhook(
    string $secret,
    ?string $id,
    ?string $timestamp,
    ?string $signatures,
    string $rawBody,
    ?int $now = null
): bool {
    if ($id === null || $id === '' || $signatures === null || $timestamp === null
        || preg_match('/^[0-9]{1,12}$/D', $timestamp) !== 1) {
        return false;
    }

    // An old timestamp is a replay of a webhook someone kept.
    if (abs(($now ?? time()) - (int) $timestamp) > PAYMENTHOOD_TOLERANCE_SECONDS) {
        return false;
    }

    $key = base64_decode(str_starts_with($secret, 'whsec_') ? substr($secret, 6) : $secret, true);
    if ($key === false || $key === '') {
        return false;
    }

    $expected = base64_encode(hash_hmac('sha256', $id . '.' . $timestamp . '.' . $rawBody, $key, true));

    // One entry per signing secret, separated by spaces: any one that matches is enough.
    $valid = false;
    foreach (explode(' ', $signatures) as $entry) {
        $parts = explode(',', $entry, 2);
        if (count($parts) === 2 && $parts[0] === 'v1' && hash_equals($expected, $parts[1])) {
            $valid = true;
        }
    }

    return $valid;
}
