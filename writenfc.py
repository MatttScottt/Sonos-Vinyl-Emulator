import nfc
import ndef

TEXT_TO_WRITE = "spotify:album:2dfTV7CktUEBkZCHiB7VQB"

def on_connect(tag):
    if tag.ndef is None:
        print("This tag does not support NDEF.")
        return False

    if not tag.ndef.is_writeable:
        print("This tag is not writeable.")
        return False

    tag.ndef.records = [ndef.TextRecord(TEXT_TO_WRITE)]
    print("Successfully wrote: ", TEXT_TO_WRITE)
    return False

clf = nfc.ContactlessFrontend('tty:serial0:pn532')

print("Tap an NFC tag to write the Spotify album URI...")

clf.connect(rdwr={'on-connect': on_connect})

clf.close()