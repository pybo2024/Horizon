#!/usr/bin/env python3
"""Create a Gmail label/folder via IMAP and file today's Horizon summaries into it."""

from __future__ import annotations

import argparse
import base64
from datetime import datetime, timedelta, timezone
import imaplib
import os
import sys
import time


def encode_imap_utf7(name: str) -> str:
    """Encode a mailbox name using IMAP Modified UTF-7 (RFC 3501 section 5.1.3)."""
    result: list[str] = []
    non_ascii: list[str] = []

    def flush_non_ascii() -> None:
        if not non_ascii:
            return
        raw = "".join(non_ascii).encode("utf-16-be")
        b64 = base64.b64encode(raw).decode("ascii").rstrip("=").replace("/", ",")
        result.append(f"&{b64}-")
        non_ascii.clear()

    for ch in name:
        code = ord(ch)
        if 0x20 <= code <= 0x7E:
            flush_non_ascii()
            result.append("&-" if ch == "&" else ch)
        else:
            non_ascii.append(ch)
    flush_non_ascii()
    return "".join(result)


def quote_mailbox(encoded_name: str) -> str:
    escaped = encoded_name.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def ensure_folder(mail: imaplib.IMAP4_SSL, folder_name: str) -> str:
    encoded = encode_imap_utf7(folder_name)
    quoted = quote_mailbox(encoded)
    status, data = mail.create(quoted)
    if status == "OK":
        print(f"Created Gmail folder: {folder_name}")
    else:
        detail = b" ".join(d for d in (data or []) if isinstance(d, bytes)).decode(
            "utf-8", errors="replace"
        )
        if "ALREADYEXISTS" in detail.upper():
            print(f"Gmail folder already exists: {folder_name}")
        else:
            # Verify whether the folder is selectable before failing.
            sel_status, _ = mail.select(quoted, readonly=True)
            if sel_status != "OK":
                raise RuntimeError(
                    f"Failed to create or access Gmail folder '{folder_name}': {detail}"
                )
            print(f"Verified existing Gmail folder: {folder_name}")
    return quoted


def file_todays_summaries(
    gmail_address: str,
    email_password: str,
    folder_name: str,
    subject_prefix: str = "Horizon Summary",
    wait_seconds: int = 8,
    archive_from_inbox: bool = True,
) -> int:
    if wait_seconds > 0:
        time.sleep(wait_seconds)

    since_date = (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%d-%b-%Y")

    with imaplib.IMAP4_SSL("imap.gmail.com", 993) as mail:
        mail.login(gmail_address, email_password)
        target_mailbox = ensure_folder(mail, folder_name)

        status, _ = mail.select("INBOX")
        if status != "OK":
            raise RuntimeError("Failed to select INBOX")

        status, data = mail.uid(
            "SEARCH", None, "SINCE", since_date, "SUBJECT", f'"{subject_prefix}"'
        )
        if status != "OK":
            raise RuntimeError("Failed to search INBOX for Horizon summaries")

        raw_uids = data[0].split() if data and data[0] else []
        if not raw_uids:
            print(
                f"No messages matching subject '{subject_prefix}' found in INBOX since {since_date}."
            )
            return 0

        moved = 0
        for uid_bytes in raw_uids:
            uid = uid_bytes.decode("ascii")
            copy_status, _ = mail.uid("COPY", uid, target_mailbox)
            if copy_status != "OK":
                print(f"Warning: failed to copy UID {uid} to '{folder_name}'", file=sys.stderr)
                continue
            moved += 1
            if archive_from_inbox:
                mail.uid("STORE", uid, "+FLAGS", r"(\Deleted)")

        if archive_from_inbox and moved > 0:
            mail.expunge()

        action = "Moved" if archive_from_inbox else "Copied"
        print(f"{action} {moved} Horizon summary email(s) into Gmail folder '{folder_name}'.")
        return moved


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ensure Gmail folder exists and file today's Horizon summaries into it."
    )
    parser.add_argument(
        "--folder",
        default="AI新闻日报",
        help="Target Gmail folder/label name (default: AI新闻日报)",
    )
    parser.add_argument(
        "--subject-prefix",
        default="Horizon Summary",
        help="Subject prefix to match (default: Horizon Summary)",
    )
    parser.add_argument(
        "--wait-seconds",
        type=int,
        default=8,
        help="Seconds to wait after SMTP send before searching INBOX (default: 8)",
    )
    parser.add_argument(
        "--keep-in-inbox",
        action="store_true",
        help="Keep emails in INBOX in addition to adding the folder label",
    )
    args = parser.parse_args()

    gmail_address = os.environ.get("GMAIL_ADDRESS", "").strip()
    email_password = os.environ.get("EMAIL_PASSWORD", "").strip()
    if not gmail_address or not email_password:
        print(
            "GMAIL_ADDRESS and EMAIL_PASSWORD environment variables are required.",
            file=sys.stderr,
        )
        return 1

    file_todays_summaries(
        gmail_address=gmail_address,
        email_password=email_password,
        folder_name=args.folder,
        subject_prefix=args.subject_prefix,
        wait_seconds=args.wait_seconds,
        archive_from_inbox=not args.keep_in_inbox,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
