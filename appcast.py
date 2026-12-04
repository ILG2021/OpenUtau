import argparse
from datetime import datetime
from urllib.parse import quote

def main():
    parser = argparse.ArgumentParser('Writes Appcast XML file')
    parser.add_argument('-v', '--version', help='Version number', required=True)
    parser.add_argument('-o', '--os', help='OS name', required=True)
    parser.add_argument('-r', '--rid', help='RID', required=True)
    parser.add_argument('-f', '--file', help='File name', required=True)
    parser.add_argument('--repo', default='JackZ2024/OpenUtau', help='GitHub release repository')
    parser.add_argument('--tag', help='Release tag, defaults to the version number')
    args = parser.parse_args()

    appcast_ver = args.version
    appcast_os = args.os
    appcast_rid = args.rid
    appcast_file = args.file
    download_url = 'https://github.com/%s/releases/download/%s/%s' % (
        quote(args.repo), quote(args.tag or appcast_ver, safe=''), quote(appcast_file, safe=''))

    xml = '''<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:sparkle="http://www.andymatuschak.org/xml-namespaces/sparkle">
<channel>
    <title>OpenUtau</title>
    <language>en</language>
    <item>
    <title>OpenUtau %s</title>
    <pubDate>%s</pubDate>
    <enclosure url="%s"
                sparkle:version="%s"
                sparkle:shortVersionString="%s"
                sparkle:os="%s"
                type="application/octet-stream"
                sparkle:signature="" />
    </item>
</channel>
</rss>''' % (appcast_ver, datetime.now().strftime("%a, %d %b %Y %H:%M:%S %z"),
             download_url, appcast_ver, appcast_ver, appcast_os)

    with open("appcast.%s.xml" % (appcast_rid), 'w') as f:
        f.write(xml)


if __name__ == '__main__':
    main()
