def get_graf_data():
       # Berlin U-Bahn
       lines = {
       "U1": ["Warschauer Strasse", "U Schlesisches Tor", "Görlitzer Bahnhof",
              "Kottbusser Tor", "Prinzenstrasse", "Möckernbrücke", "Gleisdreieck",
              "Wittenbergplatz", "Nollendorfplatz", "Kurfürstendamm", "Uhlandstrasse"],

       "U2": ["Ruhleben", "Olympia-Stadion", "Neu-Westend", "Theodor-Heuss-Platz",
              "Kaiserdamm", "Sophie-Charlotte-Platz", "Bismarckstrasse", "Deutsche Oper",
              "Ernst-Reuter-Platz", "Zoo", "Wittenbergplatz", "Nollendorfplatz",
              "Bülowstrasse", "Gleisdreieck", "Mendelssohn-Bartholdy-Park",
              "Potsdamer Platz", "Mohrenstrasse", "Stadtmitte", "Hausvogteiplatz",
              "Spittelmarkt", "Märkisches Museum", "Klosterstrasse", "Alexanderplatz",
              "Rosa-Luxemburg-Platz", "Senefelderplatz", "Eberswalder Strasse",
              "Schönhauser Allee", "Vinetastrasse", "Pankow"],

       "U3": ["Krumme Lanke", "Onkel Toms Hütte", "Oskar-Helene-Heim", "Thielplatz",
              "Dahlem-Dorf", "Podbielskiallee", "Breitenbachplatz", "Rüdesheimer Platz",
              "Heidelberger Platz", "Fehrbelliner Platz", "Hohenzollernplatz",
              "Spichernstrasse", "Augsburger Strasse", "Wittenbergplatz",
              "Nollendorfplatz"],

       "U4": ["Nollendorfplatz", "Rathaus Schöneberg", "Bayerischer Platz",
              "Viktoria-Luise-Platz", "Innsbrucker Platz"],

       "U5": ["Hönow", "Louis-Lewin-Strasse", "Hellersdorf", "Cottbusser Platz",
              "Neue Grottkauer Strasse", "Kaulsdorf-Nord", "Wuhletal", "Biesdorf-Süd",
              "Tierpark", "Friedrichsfelde", "Lichtenberg", "Magdalenenstrasse",
              "Frankfurter Allee", "Samariterstrasse", "Frankfurter Tor",
              "Strausberger Platz", "Schillingstrasse", "Alexanderplatz",
              "Rotes Rathaus", "Unter den Linden", "Brandenburger Tor",
              "Hauptbahnhof"],

       "U6": ["Alt-Tegel", "Borsigwerke", "Holzhauser Strasse", "Otisstrasse",
              "Scharnweberstrasse", "Kurt-Schumacher-Platz", "Afrikanische Strasse",
              "Rehberge", "Seestrasse", "Leopoldplatz", "Wedding",
              "Reinickendorfer Strasse", "Schwartzkopffstrasse", "Zinnowitzer Strasse",
              "Oranienburger Tor", "Friedrichstrasse", "Französische Strasse",
              "Stadtmitte", "Kochstrasse", "Hallesches Tor", "Platz der Luftbrücke",
              "Paradestrasse", "Tempelhof", "Alt-Tempelhof", "Kaiserin-Augusta-Strasse",
              "Ullsteinstrasse", "Westphalweg", "Alt-Mariendorf"],

       "U7": ["Rathaus Spandau", "Altstadt Spandau", "Zitadelle", "Haselhorst",
              "Paulsternstrasse", "Rohrdamm", "Siemensdamm", "Halemweg",
              "Jakob-Kaiser-Platz", "Jungfernheide", "Mierendorffplatz",
              "Richard-Wagner-Platz", "Bismarckstrasse", "Wilmersdorfer Strasse",
              "Adenauerplatz", "Konstanzer Strasse", "Fehrbelliner Platz",
              "Blissestrasse", "Berliner Strasse", "Eisenacher Strasse",
              "Kleistpark", "Yorckstrasse", "Möckernbrücke", "Mehringdamm",
              "Gneisenaustrasse", "Südstern", "Hermannplatz", "Rathaus Neukölln",
              "Karl-Marx-Strasse", "Neukölln", "Grenzallee", "Blaschkoallee",
              "Parchimer Allee", "Britz-Süd", "Johannisthaler Chaussee",
              "Lipschitzallee", "Wutzkyallee", "Zwickauer Damm", "Rudow"],

       "U8": ["Wittenau", "Rathaus Reinickendorf", "Karl-Bonhoeffer-Nervenklinik",
              "Lindauer Allee", "Paracelsus-Bad", "Residenzstrasse", "Franz-Neumann-Platz",
              "Osloer Strasse", "Pankstrasse", "Gesundbrunnen", "Voltastrasse",
              "Bernauer Strasse", "Rosenthaler Platz", "Weinmeisterstrasse",
              "Alexanderplatz", "Jannowitzbrücke", "Heinrich-Heine-Strasse",
              "Moritzplatz", "Kottbusser Tor", "Schönleinstrasse", "Hermannplatz",
              "Boddinstrasse", "Leinestrasse", "Hermannstrasse"],

       "U9": ["Osloer Strasse", "Nauener Platz", "Leopoldplatz", "Amrumer Strasse",
              "Westhafen", "Birkenstrasse", "Turmstrasse", "Hansaplatz",
              "Zoologischer Garten", "Kurfurstendamm", "Spichernstrasse",
              "Guntzelstrasse", "Berliner Strasse", "Bundesplatz",
              "Friedrich-Wilhelm-Platz", "Walther-Schreiber-Platz",
              "Schlosstrasse", "Rathaus Steglitz"]
       }

       nodes = set()
       edges = []
       for line in lines.values():
              nodes.update(line)
              last_station = ''
              for station in line:
                     if last_station != '':
                            edges.append([last_station, station])
                     last_station = station
       return nodes, edges
