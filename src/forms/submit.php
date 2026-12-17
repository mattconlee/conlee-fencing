<?php
/**
 * Conlee Fencing concept site: form endpoint.
 *
 * Validates every form on the site server-side (quick request, contact, estimate wizard, bid desk),
 * screens bots with a honeypot and a time trap, checks uploads, and answers in JSON.
 *
 * Demo mode: RECIPIENT is empty, so valid submissions are discarded and the response says
 * delivered:false. Nothing is emailed or stored. Uploaded files stay in PHP's temp area and
 * are deleted by PHP when the request ends.
 */
declare(strict_types=1);

const RECIPIENT = '';                 // live site: an inbox address, kept in server config
const MAX_FILES = 8;
const MAX_BYTES = 10 * 1024 * 1024;   // per file
const MIN_MS    = 2500;               // faster than this is a bot

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

function out(int $code, array $data): void
{
    http_response_code($code);
    echo json_encode($data, JSON_UNESCAPED_SLASHES);
    exit;
}

function field(string $key, int $max = 300): string
{
    $v = $_POST[$key] ?? '';
    if (!is_string($v)) {
        return '';
    }
    $v = trim(str_replace(["\r", "\0"], '', $v));
    return function_exists('mb_substr') ? mb_substr($v, 0, $max) : substr($v, 0, $max);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    out(405, ['ok' => false, 'message' => 'This address only accepts form submissions.']);
}

// Bots: a filled honeypot or an impossibly fast submission gets a quiet "ok" and is dropped.
if (field('website') !== '') {
    out(200, ['ok' => true, 'delivered' => false]);
}
$t = (int) preg_replace('/\D/', '', field('_t', 16));
if ($t > 0 && ((int) round(microtime(true) * 1000) - $t) < MIN_MS) {
    out(200, ['ok' => true, 'delivered' => false]);
}

$form = field('form', 20);
if (!in_array($form, ['quick', 'contact', 'estimate', 'bid'], true)) {
    out(400, ['ok' => false, 'message' => 'Unknown form.']);
}

$bad = [];
if (field('name', 120) === '') {
    $bad[] = 'name';
}
$phone = preg_replace('/\D/', '', field('phone', 40));
if (strlen($phone) === 11 && $phone[0] === '1') {
    $phone = substr($phone, 1);
}
if (strlen($phone) !== 10) {
    $bad[] = 'phone';
}
$email = field('email', 200);
if (($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) || ($form === 'bid' && $email === '')) {
    $bad[] = 'email';
}
if (in_array($form, ['quick', 'estimate'], true) && !preg_match('/^\d{5}$/', field('zip', 10))) {
    $bad[] = 'zip';
}
if ($form === 'contact' && field('message', 3000) === '') {
    $bad[] = 'message';
}
if ($form === 'estimate' && field('address', 200) === '') {
    $bad[] = 'address';
}
if ($form === 'bid' && (field('company', 160) === '' || field('project_name', 160) === '')) {
    $bad[] = 'project';
}
if (in_array($form, ['contact', 'estimate'], true) && field('consent', 4) !== '1') {
    $bad[] = 'consent';
}

// Uploads: images or PDFs only, size-capped, counted across inputs.
$count = 0;
$finfo = class_exists('finfo') ? new finfo(FILEINFO_MIME_TYPE) : null;
foreach (['photos', 'files'] as $key) {
    if (empty($_FILES[$key]) || !is_array($_FILES[$key]['error'])) {
        continue;
    }
    foreach ($_FILES[$key]['error'] as $i => $err) {
        if ($err === UPLOAD_ERR_NO_FILE) {
            continue;
        }
        $count++;
        $tmp = $_FILES[$key]['tmp_name'][$i] ?? '';
        if ($err !== UPLOAD_ERR_OK || !is_uploaded_file($tmp) || ($_FILES[$key]['size'][$i] ?? 0) > MAX_BYTES) {
            $bad[] = 'files';
            continue;
        }
        $mime = $finfo ? (string) $finfo->file($tmp) : '';
        if ($finfo && !preg_match('#^(image/|application/pdf$)#', $mime)) {
            $bad[] = 'files';
        }
    }
}
if ($count > MAX_FILES) {
    $bad[] = 'files';
}

if ($bad) {
    out(422, ['ok' => false, 'fields' => array_values(array_unique($bad)), 'message' => 'Please check the highlighted fields and try again.']);
}

if (RECIPIENT === '') {
    out(200, ['ok' => true, 'delivered' => false, 'message' => 'Concept site: the form works, but no inbox is connected, so nothing was sent.']);
}

// A live deployment would deliver the request here (SMTP with credentials from server config).
out(200, ['ok' => true, 'delivered' => true]);
