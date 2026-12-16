"""Make the New Zealand copy of index.html for the cyberattacks.nz repo.
Same page and data; only the head (title, links, social preview) changes.
Usage: python3 build_nz.py index.html nz/index.html"""
import sys,re
s=open(sys.argv[1]).read()
R=[('<html lang="en-AU">','<html lang="en-NZ">'),
 ('<title>Cyber attacks in Australia: live tracker · CyberAttacks.au</title>','<title>Cyber attacks in New Zealand: live tracker · CyberAttacks.nz</title>'),
 ('https://cyberattacks.au/','https://cyberattacks.nz/'),
 ('<meta property="og:site_name" content="CyberAttacks.au">','<meta property="og:site_name" content="CyberAttacks.nz">'),
 ('<meta property="og:locale" content="en_AU">','<meta property="og:locale" content="en_NZ">'),
 ('content="CyberAttacks.au: live tracker of cyber attacks in Australia, by Pavel Chmelar"','content="CyberAttacks.nz: live tracker of cyber attacks in New Zealand, by Pavel Chmelar"')]
for a,b in R:
    assert a in s, a
    s=s.replace(a,b)
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Every New Zealand cyber attack and data breach since November 2026 in one place: who\'s been hit, what was taken and what to do. Updated every few hours.">',s,count=1)
s=re.sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="New Zealand cyber attack tracker: one calm place to follow it all">',s,count=1)
s=re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="Who\'s been hit, what was taken and what to do. Every New Zealand cyber attack and data breach since November, updated every few hours.">',s,count=1)
open(sys.argv[2],'w').write(s)
print('ok')
