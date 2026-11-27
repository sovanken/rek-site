"""Builds Rek's public pages: index.html and privacy/index.html (English + Khmer). Run: python build.py"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = """
:root { --bg: #f6efe2; --ink: #2a1a0c; --muted: #6b5640; --gold: #8a5a12; --line: #e3d5bb; color-scheme: light; }
@media (prefers-color-scheme: dark) { :root { --bg: #160f09; --ink: #f1e4c6; --muted: #cdb98f; --gold: #f2c75e; --line: #3a2a1a; color-scheme: dark; } }
html, body { background: var(--bg); color: var(--ink); }
body { margin: 0; font-family: "Kantumruy Pro", system-ui, sans-serif; line-height: 1.7; }
.wrap { max-width: 720px; margin: 0 auto; padding: 32px max(16px, env(safe-area-inset-right, 0px)) 64px max(16px, env(safe-area-inset-left, 0px)); }
h1 { font-family: "Moul", serif; font-weight: 400; color: var(--gold); font-size: 28px; line-height: 1.6; margin: 0 0 4px; }
h2 { font-size: 18px; margin: 28px 0 6px; }
.muted { color: var(--muted); font-size: 14px; }
nav { display: flex; gap: 16px; flex-wrap: wrap; margin: 8px 0 24px; } nav a { color: var(--gold); font-weight: 600; }
hr { border: 0; border-top: 1px solid var(--line); margin: 40px 0; }
"""


def page(title, body):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{title}</title>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Moul&family=Kantumruy+Pro:wght@400;600;700&display=swap">'
            f'<style>{CSS}</style></head><body><div class="wrap">{body}</div></body></html>\n')


PRIVACY = '''
<h1>Rek · រែក</h1>
<p class="muted">Privacy policy · Effective 27 November 2026</p>
<nav><a href="#en">English</a><a href="#km">ខ្មែរ</a></nav>
<section id="en" lang="en">
<h2>The short version</h2>
<p>Rek does not collect, send or share any personal information. There is no account, no advertising, no analytics and nothing to buy. The game does not use the internet.</p>
<h2>What stays on your phone</h2>
<p>To let you continue a game and see your records, Rek saves these on your phone only:</p>
<ul>
<li>your settings (sound, hints, language and so on);</li>
<li>your coins, the boards and pieces you have unlocked, and your daily reward days;</li>
<li>your records (wins, losses, draws) and the moves of the games you play.</li>
</ul>
<p>None of this ever leaves your phone. You can delete the saved games at any time in Settings → Game data, and removing the app deletes everything.</p>
<h2>Permissions</h2>
<p>Rek asks for no special permissions: no location, camera, microphone, contacts or files.</p>
<h2>Children</h2>
<p>Rek collects no information from anyone, including children.</p>
<h2>Changes</h2>
<p>If this policy ever changes, the new version will be posted on this page with a new date.</p>
<h2>Contact</h2>
<p>Questions about this policy can be sent to the contact email shown on Rek's Google Play page.</p>
</section>
<hr>
<section id="km" lang="km">
<h2>សង្ខេប</h2>
<p>ល្បែងរែក មិនប្រមូល មិនផ្ញើ និងមិនចែករំលែកព័ត៌មានផ្ទាល់ខ្លួនណាមួយឡើយ ។ គ្មានគណនី គ្មានការផ្សាយពាណិជ្ជកម្ម គ្មានការតាមដាន និងគ្មានអ្វីត្រូវទិញ ។ ល្បែងនេះមិនប្រើអ៊ីនធឺណិតទេ ។</p>
<h2>អ្វីដែលរក្សាទុកតែលើទូរស័ព្ទរបស់អ្នក</h2>
<p>ដើម្បីឱ្យអ្នកអាចលេងបន្ត និងមើលកំណត់ត្រាបាន រែករក្សាទុករបស់ទាំងនេះតែលើទូរស័ព្ទរបស់អ្នកប៉ុណ្ណោះ ៖</p>
<ul>
<li>ការកំណត់ (សំឡេង ការបង្ហាញផ្លូវដើរ ភាសា ។ល។)</li>
<li>កាក់ ក្ដារ និងគ្រាប់ដែលបានទិញ និងថ្ងៃរង្វាន់ប្រចាំថ្ងៃ</li>
<li>កំណត់ត្រា (ឈ្នះ ចាញ់ ស្មើ) និងការដើរនៃល្បែងដែលអ្នកលេង</li>
</ul>
<p>ទិន្នន័យទាំងនេះ មិនដែលចេញពីទូរស័ព្ទរបស់អ្នកទេ ។ អ្នកអាចលុបល្បែងដែលបានរក្សាទុក នៅក្នុង ការកំណត់ → ទិន្នន័យល្បែង ហើយការលុបកម្មវិធីចោល នឹងលុបទាំងអស់ ។</p>
<h2>ការអនុញ្ញាត</h2>
<p>រែកមិនសុំការអនុញ្ញាតពិសេសណាមួយទេ ៖ គ្មានទីតាំង កាមេរ៉ា មីក្រូហ្វូន ទំនាក់ទំនង ឬឯកសារ ។</p>
<h2>កុមារ</h2>
<p>រែកមិនប្រមូលព័ត៌មានពីនរណាម្នាក់ទេ រួមទាំងកុមារផង ។</p>
<h2>ការផ្លាស់ប្ដូរ</h2>
<p>បើគោលការណ៍នេះផ្លាស់ប្ដូរ កំណែថ្មីនឹងដាក់នៅទំព័រនេះ ជាមួយកាលបរិច្ឆេទថ្មី ។</p>
<h2>ទំនាក់ទំនង</h2>
<p>សំណួរអំពីគោលការណ៍នេះ អាចផ្ញើទៅអ៊ីមែលដែលមាននៅលើទំព័ររបស់រែក ក្នុង Google Play ។</p>
</section>
'''

INDEX = '''
<h1>Rek · រែក</h1>
<p>Rek is the Khmer board game on your phone: play the computer at three levels, or face a friend on one phone. In Khmer and English.</p>
<p lang="km">រែក ជាល្បែងក្ដារខ្មែរ លើទូរស័ព្ទរបស់អ្នក ៖ លេងជាមួយកុំព្យូទ័របីកម្រិត ឬទល់មុខមិត្តភក្ដិលើទូរស័ព្ទតែមួយ ។ ភាសាខ្មែរ និងអង់គ្លេស ។</p>
<nav><a href="privacy/">Privacy policy · គោលការណ៍ឯកជនភាព</a></nav>
'''

os.makedirs(os.path.join(HERE, 'privacy'), exist_ok=True)
open(os.path.join(HERE, 'privacy', 'index.html'), 'w', encoding='utf-8').write(page('Rek · Privacy policy', PRIVACY))
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(page('Rek · Khmer board game', INDEX))
open(os.path.join(HERE, '.nojekyll'), 'w').write('')
print('built')
