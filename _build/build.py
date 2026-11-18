# Builds every *.src.html in the Mitzi site folder into its .html: inlines the mascot and paw doodles.
# Run from the site folder: python3 -I _build/build.py [--preview]
import os, re, sys, glob
SP = os.path.dirname(os.path.abspath(__file__))
m = open(os.path.join(SP, 'mascot.svg')).read()
m = re.sub(r' width="120" height="120" class="[^"]*"', '', m, 1).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
def paw(x, y, r):
    return (f'<g transform="translate({x} {y}) rotate({r})">'
            '<path d="M0 3c-4.6 0-8 3-8 6.2 0 2.6 2.4 3.6 4.4 3.1 1.4-.3 2.4-.9 3.6-.9s2.2.6 3.6.9c2 .5 4.4-.5 4.4-3.1C8 6 4.6 3 0 3z"/>'
            '<ellipse cx="-7.4" cy="-1.6" rx="2.3" ry="3"/><ellipse cx="-2.6" cy="-5.6" rx="2.4" ry="3.2"/>'
            '<ellipse cx="2.8" cy="-5.4" rx="2.4" ry="3.2"/><ellipse cx="7.4" cy="-1.2" rx="2.3" ry="3"/></g>')
paws = ('<svg class="paws" viewBox="0 0 92 28" aria-hidden="true" fill="currentColor">' + paw(12, 15, -14) + paw(46, 11, 6) + paw(80, 15, -8) + '</svg>')
preview = '''<script>/* preview only: ?font=a|b|c */
try { var f = new URLSearchParams(location.search).get('font'); if (/^[abc]$/.test(f)) document.documentElement.dataset.font = f } catch (e) {}
</script>''' if '--preview' in sys.argv else ''
PRELOAD = '\n'.join(f'<link rel="preload" href="fonts/{f}" as="font" type="font/woff2" crossorigin>' for f in ('playpen-sans-hebrew-hebrew-400-normal.woff2', 'playpen-sans-latin-400-normal.woff2'))
for name in sorted(glob.glob('*.src.html')):
    out = open(name).read().replace('{MASCOT}', m).replace('{PAWS}', paws).replace('{PREVIEW}', preview).replace('{PRELOAD}', PRELOAD)
    open(name.replace('.src.html', '.html'), 'w').write(out)
    print(name, len(out))
