<?php
// Emails website enquiries. CONFIRM both addresses; FROM must be a mailbox on this domain.
const TO   = 'info@ambikaaev.com';
const FROM = 'website@ambikaaev.com';

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');

function reply(int $code, bool $ok): void {
    http_response_code($code);
    echo json_encode(['ok' => $ok]);
    exit;
}
function field(string $key, int $max = 80): string {
    $v = $_POST[$key] ?? '';
    if (!is_string($v)) return '';
    return substr(trim(preg_replace('/[\x00-\x1F\x7F]+/', ' ', $v)), 0, $max);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') reply(405, false);
if (field('website') !== '') reply(200, true); // bot trap

$name  = field('name');
$phone = field('phone', 16);
$city  = field('city');
$state = field('state');
$type  = field('type');
$model = field('model');
$digits = preg_replace('/\D/', '', $phone);
if ($name === '' || $city === '' || $state === '' || strlen($digits) < 10 || strlen($digits) > 13) reply(422, false);

// At most 5 enquiries per visitor per hour
$file = sys_get_temp_dir() . '/ambika_' . hash('sha256', $_SERVER['REMOTE_ADDR'] ?? '');
$recent = array_filter(explode("\n", (string) @file_get_contents($file)), fn($t) => (int) $t > time() - 3600);
if (count($recent) >= 5) reply(429, false);
@file_put_contents($file, implode("\n", [...$recent, time()]), LOCK_EX);

$body = "Name: $name\nMobile: $phone\nWants to: $type\nModel: " . ($model ?: 'Not sure yet') . "\nCity: $city\nState: $state\n";
$sent = mail(TO, 'Website enquiry', $body, "From: Ambikaa EV website <" . FROM . ">\r\nContent-Type: text/plain; charset=utf-8", '-f' . FROM);
reply($sent ? 200 : 500, $sent);