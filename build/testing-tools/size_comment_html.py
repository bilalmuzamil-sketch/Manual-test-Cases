"""size_comment_html.py — the second step after posting a Jira comment with pictures (QA lead, 24 Dec 2026: "they stay too small to be seen"):
prints the comment body to send back with addOrEditJiraIssueComment + commentId, each picture with its true width and height, across the full width.
Pictures appended with inlineFileId have no size, and Jira draws them tiny until somebody presses Edit and Save.
Usage: python3 size_comment_html.py <body.html as posted, without pictures> <mediaId>=<picture.png> [...] > sized.html   (pictures in the order they were posted)"""
import struct, sys


def size(p):
    b = open(p, 'rb').read(24)
    if b[:8] != b'\x89PNG\r\n\x1a\n': sys.exit(f'{p}: not a PNG')
    return struct.unpack('>II', b[16:24])


def figure(mid, w, h): return (f'<figure data-type="media-single" data-layout="full-width"><div data-type="media" data-media-type="file" data-id="{mid}" data-collection="" '
                               f'data-width="{w}" data-height="{h}"></div></figure>')


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    print(open(sys.argv[1], encoding='utf-8').read().strip() + ''.join(figure(a.split('=', 1)[0], *size(a.split('=', 1)[1])) for a in sys.argv[2:]))
