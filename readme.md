Вивід програми:
DFS:  [('Alexanderplatz', 'Rosa-Luxemburg-Platz'), ('Alexanderplatz', 'Schillingstrasse'), ('Alexanderplatz', 'Rotes Rathaus'), ('Klosterstrasse', 'Märkisches Museum'), ('Märkisches Museum', 'Spittelmarkt'), ('Spittelmarkt', 'Hausvogteiplatz'), ('Hausvogteiplatz', 'Stadtmitte'), ('Stadtmitte', 'Mohrenstrasse'), ('Stadtmitte', 'Kochstrasse')]
BFS:  [('Alexanderplatz', 'Rosa-Luxemburg-Platz'), ('Alexanderplatz', 'Schillingstrasse'), ('Alexanderplatz', 'Rotes Rathaus'), ('Alexanderplatz', 'Weinmeisterstrasse'), ('Alexanderplatz', 'Jannowitzbrücke'), ('Klosterstrasse', 'Märkisches Museum'), ('Rosa-Luxemburg-Platz', 'Senefelderplatz'), ('Schillingstrasse', 'Strausberger Platz'), ('Rotes Rathaus', 'Unter den Linden')]

Порядок обходу нод відповідає заданому для цих алгоритмів. (можна порявняти з мапою Берлінського метро: https://upload.wikimedia.org/wikipedia/commons/9/9b/U-Bahn_Berlin_-_Netzplan.svg )
Алгоритм DFS або "пошук у глибину" відвідує рекурсивно сусідні вершини від заданої, тоді як алгоритм BFS (пошук у ширину) відвідує всі вершини у порядку збільшення їх рівня
