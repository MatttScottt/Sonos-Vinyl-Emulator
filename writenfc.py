import nfc
import ndef
import argparse

parser = argparse.ArgumentParser(description='Write a Spotify album URI to an NFC tag.')
parser.add_argument('uri', type=str, help='The Spotify album URI to write to the NFC tag.')

args = parser.parse_args()

# TEXT_TO_WRITE = "spotify:album:" + args.uri
TEXT_TO_WRITE = "spotify:user:spotify:playlist:" + args.uri

print("Final link to be written: ", TEXT_TO_WRITE)
# TEXT_TO_WRITE = "spotify:album:2dfTV7CktUEBkZCHiB7VQB"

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