<?php
// Formulaire de devis Novéo Clean Services — formulaire HTML classique, aucun service tiers.
// 1) sauvegarde CSV hors du dossier public, 2) e-mail avec photos en pièces jointes, 3) redirection vers /merci/.
date_default_timezone_set('Europe/Paris');

$DEST    = 'contact@noveoclean.fr';                     // à confirmer avec Frédéric (boîte réellement relevée)
$BCC     = 'aymeric@cleanibat.fr';                      // copie cachée
$FROM    = 'Site Novéo Clean <no-reply@noveoclean.fr>'; // domaine du site : SPF/DKIM à vérifier chez l'hébergeur
$SUBJECT = 'Demande de devis - ';
$CSV     = dirname($_SERVER['DOCUMENT_ROOT']) . '/leads_noveoclean.csv';
$THANKS  = '/merci/';
$MAX_FILES = 5; $MAX_SIZE = 8 * 1024 * 1024;

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /'); exit; }
if (!empty($_POST['_honey'])) { header('Location: ' . $THANKS); exit; }

function v($k) { return isset($_POST[$k]) ? trim(strip_tags(is_array($_POST[$k]) ? implode(', ', $_POST[$k]) : $_POST[$k])) : ''; }
// PHP remplace les espaces et les points des noms de champs par « _ »
$nom = v('Nom'); $tel = v('Téléphone'); $email = v('Email'); $ville = v('Localité'); $cp = v('Code_postal');
$presta = v('Prestation'); $client = v('Client'); $acces = v('Accès'); $freq = v('Fréquence');
$msg = v('Message'); $rappel = v('Rappel'); $src = v('Source');

if ($nom === '' || strlen(preg_replace('/\D/', '', $tel)) < 10) { header('Location: /?erreur=formulaire#devis'); exit; }
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) $email = '';

// 1) Sauvegarde avant tout envoi
$fh = @fopen($CSV, 'a');
if ($fh) {
  if (filesize($CSV) === 0) fputcsv($fh, ['date','nom','telephone','email','commune','cp','prestations','client','acces','frequence','rappel','message','source','ip'], ';');
  fputcsv($fh, [date('Y-m-d H:i:s'), $nom, $tel, $email, $ville, $cp, $presta, $client, $acces, $freq, $rappel, str_replace(["\r","\n"], ' ', $msg), $src, $_SERVER['REMOTE_ADDR'] ?? ''], ';');
  fclose($fh); @chmod($CSV, 0600);
}

// 2) E-mail (texte + photos)
$body = "Nouvelle demande de devis depuis le site\n\n"
      . "Nom         : $nom\nTéléphone   : $tel\nE-mail      : $email\nCommune     : $ville $cp\n"
      . "Prestations : $presta\nClient      : $client\nAccès       : $acces\nFréquence   : $freq\nRappel      : $rappel\nPage        : $src\n\nMessage :\n$msg\n";
$boundary = 'nv' . md5(uniqid('', true));
$headers = "From: $FROM\r\n" . ($email ? "Reply-To: $email\r\n" : '') . "Bcc: $BCC\r\nMIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$boundary\"\r\n";
$mail = "--$boundary\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n\r\n$body\r\n";
if (!empty($_FILES['photos']['name'][0])) {
  $n = 0;
  foreach ($_FILES['photos']['tmp_name'] as $i => $tmp) {
    if ($n >= $MAX_FILES || !is_uploaded_file($tmp) || $_FILES['photos']['size'][$i] > $MAX_SIZE) continue;
    $type = mime_content_type($tmp);
    if (strpos($type, 'image/') !== 0) continue;
    $name = preg_replace('/[^A-Za-z0-9._-]/', '_', basename($_FILES['photos']['name'][$i]));
    $mail .= "--$boundary\r\nContent-Type: $type; name=\"$name\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$name\"\r\n\r\n" . chunk_split(base64_encode(file_get_contents($tmp))) . "\r\n";
    $n++;
  }
}
$mail .= "--$boundary--";
@mail($DEST, '=?UTF-8?B?' . base64_encode($SUBJECT . $nom . ($ville ? " ($ville)" : '')) . '?=', $mail, $headers);

// 3) Page de remerciement (GTM : déclencheur « affichage de page » sur /merci/ ou « envoi de formulaire »)
header('Location: ' . $THANKS . '?src=' . rawurlencode($src));
exit;
