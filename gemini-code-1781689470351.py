html_content = """<!DOCTYPE html>
<html lang="hu">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Térgeometria Lépésről Lépésre - 8. Osztály</title>
    <style>
        :root {
            --bg-color: #f1f5f9;
            --slide-bg: #ffffff;
            --text-main: #334155;
            --heading: #0f172a;
            --accent-blue: #0284c7;
            --accent-orange: #ea580c;
            --highlight-bg: #e0f2fe;
            --plane-bg: #fef3c7;
        }
        body, html {
            margin: 0;
            padding: 0;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background: var(--bg-color);
            color: var(--text-main);
            line-height: 1.6;
            overflow: hidden;
        }
        .deck {
            display: flex;
            flex-direction: column;
            height: 100vh;
            overflow-y: scroll;
            scroll-snap-type: y mandatory;
            scroll-behavior: smooth;
        }
        .slide {
            flex: 0 0 100vh;
            scroll-snap-align: start;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem;
            box-sizing: border-box;
            position: relative;
        }
        .card {
            background: var(--slide-bg);
            border-radius: 16px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
            padding: 3rem;
            max-width: 1200px;
            width: 100%;
            display: grid;
            grid-template-columns: 1.2fr 1fr;
            gap: 3rem;
            align-items: center;
            max-height: 90vh;
            overflow-y: auto;
        }
        .card-full {
            grid-template-columns: 1fr;
            text-align: center;
        }
        h1 { font-size: 3rem; color: var(--heading); margin-bottom: 1rem; }
        h2 { font-size: 2.2rem; color: var(--accent-blue); margin-top: 0; border-bottom: 3px solid var(--accent-blue); padding-bottom: 0.5rem; display: inline-block; }
        .content-text { font-size: 1.1rem; }
        .step { margin-bottom: 1.2rem; background: #f8fafc; padding: 1rem; border-radius: 8px; border-left: 4px solid #cbd5e1; }
        .theorem {
            background: var(--highlight-bg);
            border-left: 6px solid var(--accent-blue);
            padding: 1.2rem;
            margin: 1.5rem 0;
            font-weight: 600;
            border-radius: 0 8px 8px 0;
            color: #0369a1;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        .plane {
            background: var(--plane-bg);
            color: #b45309;
            padding: 0.2rem 0.6rem;
            border-radius: 6px;
            font-family: 'Courier New', Courier, monospace;
            font-weight: bold;
            display: inline-block;
        }
        .line {
            background: #f1f5f9;
            color: #475569;
            padding: 0.2rem 0.6rem;
            border-radius: 6px;
            font-family: 'Courier New', Courier, monospace;
            font-weight: bold;
            border: 1px solid #cbd5e1;
            display: inline-block;
        }
        .hl-orange { color: var(--accent-orange); font-weight: bold; }
        .hl-blue { color: var(--accent-blue); font-weight: bold; }
        .visual {
            background: #f8fafc;
            border: 2px solid #e2e8f0;
            border-radius: 12px;
            padding: 2rem;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100%;
            min-height: 400px;
        }
        svg {
            max-width: 100%;
            max-height: 100%;
            width: 350px;
            filter: drop-shadow(0px 4px 6px rgba(0,0,0,0.1));
        }
        .nav-hint {
            position: fixed;
            bottom: 1.5rem;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(15, 23, 42, 0.8);
            color: white;
            padding: 0.75rem 1.5rem;
            border-radius: 30px;
            font-size: 1rem;
            pointer-events: none;
            backdrop-filter: blur(4px);
            z-index: 1000;
            animation: bounce 2s infinite;
        }
        @keyframes bounce {
            0%, 20%, 50%, 80%, 100% { transform: translateX(-50%) translateY(0); }
            40% { transform: translateX(-50%) translateY(-10px); }
            60% { transform: translateX(-50%) translateY(-5px); }
        }
        .math { font-style: italic; font-weight: bold; font-family: 'Times New Roman', Times, serif; color: #1e293b; }
    </style>
</head>
<body>

    <div class="deck">
        
        <div class="slide">
            <div class="card card-full">
                <h1>Térgeometria Feladatok Megoldása</h1>
                <p style="font-size: 1.5rem; color: #64748b; margin-bottom: 2rem;">8. Osztályos Romániai Tananyag (Képességvizsga felkészítő)</p>
                <div style="background: #fffbeb; border: 1px solid #fde68a; padding: 2rem; border-radius: 8px; display: inline-block; max-width: 800px; margin: 0 auto; text-align: left;">
                    <p><strong>Megjegyzés:</strong> Mivel az eredeti fájl nem lett csatolva, a 8. osztályos tananyag 6 legfontosabb, a hivatalos vizsgákon (Evaluare Națională) leggyakrabban előforduló típusfeladatát dolgoztam ki.</p>
                    <p>A prezentáció végigvezet a kocka, gúla és hasáb feladatokon, lépésről lépésre elmagyarázva a síkok, egyenesek és tételek (pl. Pitagorasz, 3 Merőleges Tétele) helyes használatát. Görgess lefelé a kezdéshez!</p>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>1. Kocka Testátlója</h2>
                    <p><strong>Feladat:</strong> Számítsd ki a 10 cm élű kocka <span class="line">AC'</span> testátlójának hosszát!</p>
                    
                    <div class="theorem">
                        Tétel: Pitagorasz-tétel alkalmazása térben, két egymásra merőleges síkban.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> Először az alap, azaz az <span class="plane">(ABC)</span> síkban dolgozunk. A négyzet alapátlóját, az <span class="line">AC</span> szakaszt számoljuk ki Pitagorasz-tétellel: 
                        <br> <span class="math">AC = &radic;(10&sup2; + 10&sup2;) = 10&radic;2</span> cm. <span class="hl-orange">(Narancs színnel jelölve)</span>
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> Váltsunk át az átlós <span class="plane">(ACC')</span> síkra! Mivel a <span class="line">CC'</span> él merőleges az <span class="plane">(ABC)</span> síkra, ezért merőleges a benne lévő <span class="line">AC</span> egyenesre is.
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> A derékszögű &Delta;ACC' háromszögben újra Pitagorasz-tételt írunk fel a testátlóra:
                        <br> <span class="math">AC' = &radic;(AC&sup2; + CC'&sup2;) = &radic;(200 + 100) = 10&radic;3</span> cm. <span class="hl-blue">(Kék színnel jelölve)</span>
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 -20 240 240" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M100,100 L50,150" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L200,100" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L100,0" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <polygon points="50,150 150,150 200,100 200,0 100,0 50,50" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L50,50 L150,50 L150,150 Z" stroke="#334155"/>
                        <path d="M150,50 L200,0" stroke="#334155"/>
                        
                        <path d="M50,150 L200,100" stroke="#ea580c" stroke-width="4"/> <path d="M50,150 L200,0" stroke="#0284c7" stroke-width="5"/>   <text x="35" y="165" fill="#334155" stroke="none" font-size="14">A</text>
                        <text x="155" y="165" fill="#334155" stroke="none" font-size="14">B</text>
                        <text x="210" y="105" fill="#334155" stroke="none" font-size="14">C</text>
                        <text x="40" y="45" fill="#334155" stroke="none" font-size="14">A'</text>
                        <text x="210" y="-5" fill="#334155" stroke="none" font-size="14">C'</text>
                    </svg>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>2. Egyenes és Sík Szöge</h2>
                    <p><strong>Feladat:</strong> Határozd meg az <span class="line">A'B</span> egyenes és az <span class="plane">(ABC)</span> sík által bezárt szöget egy kockában!</p>
                    
                    <div class="theorem">
                        Tétel: Egy egyenes és egy sík szöge megegyezik az egyenes és annak a síkra eső merőleges vetülete által bezárt szöggel.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> Keressük meg az <span class="line">A'B</span> egyenes vetületét az <span class="plane">(ABC)</span> síkon. A 'B' pont már eleve a síkban van.
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> Az <span class="line">A'A</span> él merőleges az <span class="plane">(ABC)</span> síkra, tehát az 'A'' pont vetülete az 'A' pont. Így az egész egyenes vetülete az <span class="line">AB</span> egyenes lesz. <span class="hl-orange">(Narancs)</span>
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> A keresett szög az eredeti egyenes <span class="hl-blue">(Kék A'B)</span> és a vetület <span class="hl-orange">(Narancs AB)</span> által bezárt szög: azaz az <span class="math">&ang;A'BA</span>.
                    </div>
                    <div class="step">
                        <strong>4. Lépés:</strong> Az <span class="plane">(ABB')</span> síkban lévő &Delta;A'AB egyenlő szárú derékszögű háromszög, mivel az <span class="math">AA' = AB</span>. Ezért a keresett szög pontosan <strong>45&deg;</strong>.
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 -20 240 240" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M100,100 L50,150" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L200,100" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L100,0" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <polygon points="50,150 150,150 200,100 200,0 100,0 50,50" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L50,50 L150,50 L150,150 Z" stroke="#334155"/>
                        <path d="M150,50 L200,0" stroke="#334155"/>
                        
                        <path d="M50,150 L150,150" stroke="#ea580c" stroke-width="4"/> <path d="M50,50 L150,150" stroke="#0284c7" stroke-width="5"/>   <text x="35" y="165" fill="#334155" stroke="none" font-size="14">A</text>
                        <text x="155" y="165" fill="#334155" stroke="none" font-size="14">B</text>
                        <text x="40" y="45" fill="#334155" stroke="none" font-size="14">A'</text>
                    </svg>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>3. Gúla Apotémájának Kiszámítása</h2>
                    <p><strong>Feladat:</strong> Adott a VABCD szabályos négyszög alapú gúla. Alapél = 12, Magasság (VO) = 8. Keresd meg a <span class="line">VM</span> apotémát!</p>
                    
                    <div class="theorem">
                        Tétel: A gúla magassága, az alap apotémája és a gúla apotémája egy derékszögű háromszöget alkotnak.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> Legyen M a <span class="line">BC</span> él felezőpontja. Célpontunk a <span class="plane">(VOM)</span> sík, ahol a magasság és az apotéma találkozik.
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> Az alap egy négyzet, így az O középpontból a BC oldalra húzott merőleges (<span class="line">OM</span>) pontosan az alap élének a fele: <span class="math">OM = 12 / 2 = 6</span>. <span class="hl-orange">(Narancs OM)</span>
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> Mivel a <span class="line">VO</span> magasság merőleges az <span class="plane">(ABC)</span> síkra, így merőleges az <span class="line">OM</span> egyenesre is. Kapunk egy derékszögű &Delta;VOM háromszöget.
                    </div>
                    <div class="step">
                        <strong>4. Lépés:</strong> Pitagorasz-tétel alkalmazása: <span class="math">VM&sup2; = VO&sup2; + OM&sup2; = 8&sup2; + 6&sup2; = 64 + 36 = 100</span>.
                        A gúla apotémája tehát <span class="math">VM = 10</span>. <span class="hl-blue">(Kék VM)</span>
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 0 240 200" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M50,150 L100,110 L200,110" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,110 L125,20" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M50,150 L200,110" stroke-dasharray="4,4" stroke="#cbd5e1"/>
                        <path d="M150,150 L100,110" stroke-dasharray="4,4" stroke="#cbd5e1"/>
                        
                        <polygon points="50,150 150,150 200,110 125,20" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L125,20 L150,150" stroke="#334155"/>
                        
                        <path d="M125,20 L125,130" stroke="#64748b" stroke-dasharray="4,4"/> <path d="M125,130 L175,130" stroke="#ea580c" stroke-width="4"/> <path d="M125,20 L175,130" stroke="#0284c7" stroke-width="5"/>  <text x="35" y="165" fill="#334155" stroke="none" font-size="14">A</text>
                        <text x="155" y="165" fill="#334155" stroke="none" font-size="14">B</text>
                        <text x="210" y="115" fill="#334155" stroke="none" font-size="14">C</text>
                        <text x="120" y="10" fill="#334155" stroke="none" font-size="14">V</text>
                        <text x="110" y="145" fill="#334155" stroke="none" font-size="14">O</text>
                        <text x="185" y="140" fill="#0284c7" stroke="none" font-size="14">M</text>
                    </svg>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>4. Távolság a 3 Merőleges Tételével</h2>
                    <p><strong>Feladat:</strong> Határozd meg a VABCD gúla O középpontjának távolságát a <span class="plane">(VBC)</span> oldallaptól!</p>
                    
                    <div class="theorem">
                        Tétel: A három merőleges tétele (Teorema celor 3 perpendiculare). Alapvető módszer pont és sík távolságának keresésére.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> Az előző feladatból tudjuk: az <span class="plane">(ABC)</span> síkban <span class="line">OM</span> merőleges <span class="line">BC</span>-re. <span class="hl-orange">(Narancs)</span>
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> A 3 merőleges tétele szerint: Mivel <span class="math">VO &perp; (ABC)</span> és <span class="math">OM &perp; BC</span>, ebből következik, hogy a dőlt egyenes is merőleges az alapélre, azaz <span class="math">VM &perp; BC</span>.
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> A <span class="plane">(VOM)</span> síkban merőlegest húzunk az O pontból a <span class="line">VM</span> apotémára. Legyen ez <span class="line">OP</span>. <span class="hl-blue">(Kék)</span> Mivel <span class="math">OP &perp; VM</span> és <span class="math">OP &perp; BC</span> (mert BC merőleges a teljes VOM síkra), OP merőleges lesz a <span class="plane">(VBC)</span> síkra.
                    </div>
                    <div class="step">
                        <strong>4. Lépés:</strong> A keresett távolság az OP hossza. A &Delta;VOM háromszög magasság-képletével:
                        <br><span class="math">OP = (VO &middot; OM) / VM = (8 &middot; 6) / 10 = 4.8</span>.
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 0 240 200" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <polygon points="50,150 150,150 200,110 125,20" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L125,20 L150,150" stroke="#334155"/>
                        <path d="M125,20 L125,130" stroke="#64748b" stroke-dasharray="4,4"/> <path d="M125,20 L175,130" stroke="#64748b" stroke-width="2"/>  <path d="M125,130 L175,130" stroke="#ea580c" stroke-width="4"/> <path d="M125,130 L155,86" stroke="#0284c7" stroke-width="5"/>  <text x="110" y="145" fill="#334155" stroke="none" font-size="14">O</text>
                        <text x="185" y="140" fill="#334155" stroke="none" font-size="14">M</text>
                        <text x="135" y="80" fill="#0284c7" stroke="none" font-size="14">P</text>
                    </svg>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>5. Két Sík Szöge (Diéder Szög)</h2>
                    <p><strong>Feladat:</strong> Adott az ABCA'B'C' szabályos háromszög alapú hasáb. Határozd meg az <span class="plane">(A'BC)</span> és az <span class="plane">(ABC)</span> síkok szögét!</p>
                    
                    <div class="theorem">
                        Tétel: Két sík (diéder) szöge egyenlő a közös metszésvonalra azonos pontból emelt két merőleges egyenes által bezárt szöggel.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> A két sík metszésvonala a <span class="line">BC</span> egyenes. Keresnünk kell két merőlegest erre az egyenesre.
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> Az <span class="plane">(ABC)</span> síkban az alap egy szabályos háromszög. Ha M a BC felezőpontja, akkor az <span class="line">AM</span> oldalfelező egyben magasság is: <span class="math">AM &perp; BC</span>. <span class="hl-orange">(Narancs)</span>
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> A hasáb magassága <span class="math">A'A &perp; (ABC)</span>. A 3 merőleges tétele miatt: <span class="math">A'A &perp; (ABC)</span> és <span class="math">AM &perp; BC</span> &rArr; <span class="math">A'M &perp; BC</span>. <span class="hl-blue">(Kék)</span>
                    </div>
                    <div class="step">
                        <strong>4. Lépés:</strong> Mivel mindkét síkban megtaláltuk a metszésvonalra merőleges egyeneseket (az M pontban), a két sík szöge az <span class="math">&ang;A'MA</span> szög lesz a derékszögű &Delta;A'AM háromszögben.
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 -20 240 240" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M50,150 L125,110 L200,150" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M125,110 L125,10" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <polygon points="50,150 200,150 200,50 125,10 50,50" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L50,50 L200,50 L200,150 Z" stroke="#334155"/>
                        <path d="M50,50 L125,10 L200,50" stroke="#334155"/>
                        
                        <path d="M50,150 L162.5,130" stroke="#ea580c" stroke-width="4"/> <path d="M50,50 L162.5,130" stroke="#0284c7" stroke-width="5"/>  <text x="35" y="165" fill="#334155" stroke="none" font-size="14">A</text>
                        <text x="210" y="165" fill="#334155" stroke="none" font-size="14">B</text>
                        <text x="125" y="125" fill="#334155" stroke="none" font-size="14">C</text>
                        <text x="40" y="45" fill="#334155" stroke="none" font-size="14">A'</text>
                        <text x="175" y="145" fill="#0284c7" stroke="none" font-size="14">M</text>
                    </svg>
                </div>
            </div>
        </div>

        <div class="slide">
            <div class="card">
                <div class="content-text">
                    <h2>6. Pont Távolsága Egyenestől</h2>
                    <p><strong>Feladat:</strong> Az ABCDA'B'C'D' kockában határozd meg a B' pont távolságát az <span class="line">AC</span> egyenestől!</p>
                    
                    <div class="theorem">
                        Tétel: Egy pont távolsága egy egyenestől a pontból az egyenesre húzott merőleges szakasz hossza, melyet a 3 merőleges tételével is igazolhatunk.
                    </div>

                    <div class="step">
                        <strong>1. Lépés:</strong> A 'B' pont a kocka 'B'' csúcsának vetülete az <span class="plane">(ABC)</span> síkra, mivel <span class="math">B'B &perp; (ABC)</span>.
                    </div>
                    <div class="step">
                        <strong>2. Lépés:</strong> Az <span class="plane">(ABC)</span> síkban lévő négyzet átlói merőlegesen felezik egymást. Legyen O az átlók metszéspontja. Tehát <span class="math">BO &perp; AC</span>. <span class="hl-orange">(Narancs)</span>
                    </div>
                    <div class="step">
                        <strong>3. Lépés:</strong> A 3 merőleges tétele alapján: <span class="math">B'B &perp; (ABC)</span> és <span class="math">BO &perp; AC</span> &rArr; <span class="math">B'O &perp; AC</span>. A keresett távolság maga a <span class="line">B'O</span> szakasz hossza! <span class="hl-blue">(Kék)</span>
                    </div>
                    <div class="step">
                        <strong>4. Lépés:</strong> A derékszögű &Delta;B'BO háromszögben Pitagorasz-tétellel számolunk:
                        <br>Ha a kocka élét <i>a</i>-val jelöljük, <span class="math">BO = a&radic;2/2</span> és <span class="math">B'B = a</span>.
                        <br>Így <span class="math">B'O = &radic;(a&sup2; + (a&radic;2/2)&sup2;) = a&radic;6/2</span>.
                    </div>
                </div>
                <div class="visual">
                    <svg viewBox="-20 -20 240 240" stroke="black" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M100,100 L50,150" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L200,100" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <path d="M100,100 L100,0" stroke-dasharray="4,4" stroke="#94a3b8"/>
                        <polygon points="50,150 150,150 200,100 200,0 100,0 50,50" stroke="#334155" fill="#f8fafc"/>
                        <path d="M50,150 L50,50 L150,50 L150,150 Z" stroke="#334155"/>
                        <path d="M150,50 L200,0" stroke="#334155"/>
                        
                        <path d="M50,150 L200,100" stroke="#94a3b8" stroke-dasharray="2,2"/> <path d="M150,150 L125,125" stroke="#ea580c" stroke-width="4"/> <path d="M150,50 L125,125" stroke="#0284c7" stroke-width="5"/>  <text x="155" y="165" fill="#334155" stroke="none" font-size="14">B</text>
                        <text x="155" y="45" fill="#334155" stroke="none" font-size="14">B'</text>
                        <text x="110" y="140" fill="#334155" stroke="none" font-size="14">O</text>
                    </svg>
                </div>
            </div>
        </div>

    </div>

    <div class="nav-hint">&darr; Görgess lefelé a következő feladathoz</div>

    <script>
        // Kicsi script a görgetés vizuális visszajelzésének kikapcsolásához az utolsó diánál
        const deck = document.querySelector('.deck');
        const hint = document.querySelector('.nav-hint');
        deck.addEventListener('scroll', () => {
            if (deck.scrollTop + deck.clientHeight >= deck.scrollHeight - 50) {
                hint.style.display = 'none';
            } else {
                hint.style.display = 'block';
            }
        });
    </script>
</body>
</html>
"""

with open("geometria_prezentacio.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("File generated successfully: geometria_prezentacio.html")