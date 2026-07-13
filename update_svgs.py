import os

dir_path = r"c:\Users\poola\Downloads\Sushmitadasari-main\Poola Tejesh"
files = [os.path.join(dir_path, 'light.svg'), os.path.join(dir_path, 'dark.svg')]
replacements = {
    'sushmita@devos': 'tejesh@devos',
    'Sushmita Dasari': 'Poola Tejesh',
    'AI/ML Undergrad · Full-Stack Eng': 'AI Engineer · Machine Learning',
    'Andhra Pradesh, India': 'India',
    'B.Tech AI &amp; ML, CGPA 9.10': 'B.Tech CS (Data Science)',
    'sushmitadasari17@gmail.com': 'poolatejesh2006@gmail.com',
    'videoportfolio-kohl.vercel.app': 'portfolio1-tywd.vercel.app',
    'sushmita-dasari-227a40284': 'poola-tejesh',
    'Sushmitadasari': 'Tejesh135',
}

for f in files:
    if not os.path.exists(f):
        print(f"File not found: {f}")
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    for old, new in replacements.items():
        content = content.replace(old, new)
        
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print('Done!')
