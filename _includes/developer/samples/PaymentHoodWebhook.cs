// Verifies a webhook from PaymentHood (Standard Webhooks): webhook-signature holds one or more
// "v1,<base64>" entries, each the HMAC-SHA256 of "<webhook-id>.<webhook-timestamp>.<body>" made with
// the shop's signing secret, from the console's Shops page. .NET, no packages.
using System;
using System.Globalization;
using System.Linq;
using System.Security.Cryptography;
using System.Text;

public static class PaymentHoodWebhook
{
    // how far the webhook's time may be from this server's clock, either way
    private const long ToleranceSeconds = 5 * 60;

    /// <param name="secret">The shop's signing secret, whsec_..., from the console's Shops page.</param>
    /// <param name="id">The webhook-id header.</param>
    /// <param name="timestamp">The webhook-timestamp header.</param>
    /// <param name="signatures">The webhook-signature header.</param>
    /// <param name="rawBody">The body exactly as it arrived, before any JSON parsing.</param>
    /// <param name="now">The time to check the timestamp against; now by default.</param>
    public static bool Verify(string secret, string? id, string? timestamp, string? signatures, byte[] rawBody,
        DateTimeOffset? now = null)
    {
        if (string.IsNullOrEmpty(id) || string.IsNullOrEmpty(signatures) ||
            !long.TryParse(timestamp, NumberStyles.None, CultureInfo.InvariantCulture, out var seconds))
            return false;

        // an old timestamp is a replay of a webhook someone kept
        var nowSeconds = (now ?? DateTimeOffset.UtcNow).ToUnixTimeSeconds();
        if (Math.Abs(nowSeconds - seconds) > ToleranceSeconds)
            return false;

        var key = Convert.FromBase64String(secret.StartsWith("whsec_", StringComparison.Ordinal) ? secret[6..] : secret);
        var signed = Encoding.UTF8.GetBytes($"{id}.{timestamp}.").Concat(rawBody).ToArray();
        var expected = HMACSHA256.HashData(key, signed);

        // one entry per signing secret, separated by spaces: any one that matches is enough
        var valid = false;
        foreach (var entry in signatures.Split(' ', StringSplitOptions.RemoveEmptyEntries)) {
            var parts = entry.Split(',', 2);
            var given = new byte[64];
            if (parts.Length == 2 && parts[0] == "v1" && Convert.TryFromBase64String(parts[1], given, out var length))
                valid |= CryptographicOperations.FixedTimeEquals(given.AsSpan(0, length), expected);
        }

        return valid;
    }
}
