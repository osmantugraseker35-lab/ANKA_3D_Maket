[English](#english) · [Türkçe](#turkce)

![genel](render_34_on.png)
![stand](render_stand.png)

![geçmeler](render_montaj.png)

![parçalar](render_parcalar.png)

<a id="english"></a>

# ANKA 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A 1:100 static display model of the TUSAŞ ANKA-S unmanned aircraft. Not an official product; drawn as a hobby. It shows the exterior only. It has not been printed or tried yet.

Paint scheme and number follow aircraft 016 as seen in a flight photo on Wikimedia Commons. The pylons are empty.

## Size

| | Real (TUSAŞ) | Model |
|---|---|---|
| Wingspan | 17.5 m | 175 mm |
| Length | 8.6 m | 88.4 mm (including nose probe and propeller spinner) |
| Height | 3.25 m | 32.9 mm (including tail tip antennas) |

The stand base is 72 x 38 x 7.5 mm.

## Parts

| File (renksiz_STL) | Part | Face on the bed |
|---|---|---|
| 1_govde_sol | left fuselage half | cut face |
| 2_govde_sag | right fuselage half, with nose gear | cut face |
| 3_kanat | wing, one piece | underside |
| 4_kuyruk_sol, 5_kuyruk_sag | V-tail surfaces | inner face |
| 6_pervane | 3-blade pusher propeller | front face of the hub |
| 7_askilar | two empty pylons (identical) | flat face that gets sunk in |
| 8_ana_takim | two main struts, one piece | side face |
| 9_tekerler | two main wheels (identical) | outer face |
| 10_stand | base and post | underside |
| 11_govde_kamalari | front and rear fuselage keys | side face |

Parts are already in print orientation inside the STL files; do not rotate them. The pylon, wheel and key files contain two bodies.

## Printing

- FDM, 0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, supports on only for `9_tekerler`, off for all other parts ([BASKI.md](BASKI.md)).
- The wing is 175 x 15.5 mm. Laid straight on a 180 mm bed it leaves 2.5 mm at the edges. Rotate it 45 degrees in the slicer: it then takes 128 x 128 mm, leaving 26 mm on each side for a brim.
- The propeller, pylons, wheels, keys and main gear are small; use a brim (3-5 mm).
- Keep thin wall detection on: panel lines are 0.4 mm, blades and antennas 1-1.3 mm.
- The ceiling of the stand socket in the fuselage and the pylon slots under the wing are short bridges (about 5 mm at most).

## Joints

There is 0.13 mm clearance on each side.

| Where | Form |
|---|---|
| Fuselage halves | two keys: a flat 3.2 x 1.8 mm one at the front, an upright 2.2 x 2.6 mm one at the back |
| Fuselage - wing | two flat tongues, the front one long with a chamfered corner |
| Tails | L-shaped flat tongue into the seat on the fuselage (front half 3 mm, rear half 1.6 mm); long and 1.5 mm thick on the left, short and 2 mm thick on the right |
| Propeller | 2.4 x 1.7 mm pin with a clipped corner, coming out of the rear face |
| Main gear | tongue into the slot under the fuselage (same both ways) |
| Wheels | 2.0 x 1.7 mm axle |
| Pylons | 0.9 mm deep slot under the wing; narrow at the front (2.4 mm), wide at the back (4.4 mm) |
| Stand | post behind the main gear with a tongue into the fuselage |

## Assembly order

1. Glue the two keys into the slots of the left fuselage half, then close the right half onto it.
2. Glue the main gear tongue into the slot under the fuselage.
3. Fit the wheels on the axles, rim side out.
4. Seat the wing on the two tongues from above.
5. Glue the pylons under the wing, narrow end forward.
6. Push the tails into their seats. The face with the flag points outward and down.
7. Fit the propeller on the rear pin.
8. Set the aircraft on the stand: the tongue on the post goes into the fuselage, the wheels into their sockets.

If a joint is tight, sand the tongue lightly. Fix every joint with a drop of glue.

## Estimates and simplifications

- No dimensioned three-view drawing was found. Fuselage sections, nose hump, wing chord (1.28 m at the root, 0.56 m at the tip), tail angle (40 degrees from horizontal) and main gear track were judged by eye from angled photos.
- The wing has no dihedral and is somewhat thick so that it can be printed.
- The propeller was taken as 3-bladed with a 1.72 m diameter.
- One pylon per wing, position approximate.
- The belly dome, rear antenna, air intakes, panel lines and hatch positions are simplified.
- The seats at the tail roots are more prominent than on the real aircraft so that there is wall around the slot.
- The nose wheel is on the right half for printing, 0.85 mm off centre. Gear doors were not modelled.
- Wheels and axles are a bit thick compared with the real ones.
- The year digits before the number 016 are hidden behind the wing in the photo, so they were not written.
- Flag, roundels, number and the TEHLİKE (danger) marking are in the colour files only.
- No company logo.

## Regenerating

    python anka.py .
    blender --background --factory-startup --python anka_blender.py -- .

Python needs `manifold3d` and `numpy`. The stand lettering uses Arial Bold from Windows.

## Sources

The photos were used for reference only and are not in the folder.

- Dimensions: https://tusas.com/en/products/uav/operative-strategic-uav-systems/anka
- https://commons.wikimedia.org/wiki/File:ANKA_TUSAS.jpg
- https://commons.wikimedia.org/wiki/File:TAI_ANKA-S.jpg
- https://commons.wikimedia.org/wiki/File:TAI_ANKA-B.jpg
- https://commons.wikimedia.org/wiki/File:FRBR_160716_TAI_ANKA_01.jpg
- https://commons.wikimedia.org/wiki/File:TAI_Anka_Teknofest2021_(1).jpg and (3)

## Credits

Made by [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) and [Slimoo-Official](https://github.com/Slimoo-Official).

## License

Code is MIT (LICENSE), models and images are CC BY 4.0 (LICENSE-MODELS).

---

<a id="turkce"></a>

# ANKA 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

TUSAŞ ANKA-S insansız hava aracının 1:100 ölçekli durağan sergi maketi. Resmî ürün değildir, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Boyama ve numara, Wikimedia Commons'taki uçuş fotoğrafındaki 016 numaralı uçağa göredir. Askılar boştur.

## Ölçü

| | Gerçek (TUSAŞ) | Maket |
|---|---|---|
| Kanat açıklığı | 17,5 m | 175 mm |
| Boy | 8,6 m | 88,4 mm (burun çubuğu ve pervane göbeği dahil) |
| Yükseklik | 3,25 m | 32,9 mm (kuyruk uç anteni dahil) |

Stand tabanı 72 x 38 x 7,5 mm.

## Parçalar

| Dosya (renksiz_STL) | Parça | Tablaya gelen yüz |
|---|---|---|
| 1_govde_sol | sol gövde yarısı | kesim yüzü |
| 2_govde_sag | sağ gövde yarısı, burun takımı üstünde | kesim yüzü |
| 3_kanat | kanat, tek parça | alt yüz |
| 4_kuyruk_sol, 5_kuyruk_sag | V kuyruk yüzeyleri | iç yüz |
| 6_pervane | 3 palalı itici pervane | göbeğin ön yüzü |
| 7_askilar | iki boş askı (aynı parça) | gömülen düz yüz |
| 8_ana_takim | iki ana dikme, tek parça | yan yüz |
| 9_tekerler | iki ana teker (aynı parça) | dış yüz |
| 10_stand | taban ve ayak | alt yüz |
| 11_govde_kamalari | ön ve arka gövde kaması | yan yüz |

Parçalar STL içinde baskı yönünde durur, döndürmeyin. Askı, teker ve kama dosyalarında iki cisim vardır.

## Baskı

- FDM, 0,4 mm nozül, 0,12 mm katman, 3 duvar, %15 dolgu, destek yalnız `9_tekerler` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).
- Kanat 175 x 15,5 mm. 180 mm tablaya düz koyunca kenarda 2,5 mm kalır. Dilimleyicide 45 derece çevirin: 128 x 128 mm yer kaplar, her yanda 26 mm etek (brim) payı kalır.
- Pervane, askı, teker, kama ve ana takım küçüktür, etek kullanın (brim 3-5 mm).
- İnce duvar algılama açık olsun: panel çizgileri 0,4 mm, pala ve antenler 1-1,3 mm.
- Gövdede stand yuvasının tavanı ve kanat altında askı yuvaları kısa köprüdür (en çok 5 mm civarı).

## Geçmeler

Her yanda 0,13 mm boşluk var.

| Yer | Biçim |
|---|---|
| Gövde yarıları | iki kama: öndeki yatık 3,2 x 1,8 mm, arkadaki dik 2,2 x 2,6 mm |
| Gövde - kanat | iki yassı dil, öndeki uzun ve köşesi pahlı |
| Kuyruklar | gövdedeki kaideye giren L biçimli yassı dil (ön yarı 3 mm, arka yarı 1,6 mm); solda uzun ve 1,5 mm, sağda kısa ve 2 mm kalın |
| Pervane | arka yüzden çıkan 2,4 x 1,7 mm köşesi kırık pim |
| Ana takım | gövde altındaki yuvaya giren dil (iki yöne de aynı) |
| Tekerler | 2,0 x 1,7 mm aks |
| Askılar | kanat altındaki 0,9 mm derin yuva; ön ucu dar (2,4 mm), arkası geniş (4,4 mm) |
| Stand | ana takımın arkasında ayak ve gövdeye giren dil |

## Montaj sırası

1. İki kamayı sol gövdenin yuvalarına yapıştırın, sağ gövdeyi üstüne kapatın.
2. Ana takım dilini gövde altındaki yuvaya yapıştırın.
3. Tekerleri akslara takın, jant tarafı dışa.
4. Kanadı üstten iki dile oturtun.
5. Askıları kanadın altına yapıştırın, dar uç öne.
6. Kuyrukları kaidelere itin. Bayraklı yüz dışa ve aşağı bakar.
7. Pervaneyi arka pime takın.
8. Uçağı standa oturtun: ayaktaki dil gövdeye, tekerler yuvalarına.

Sıkı gelirse dili hafif zımparalayın. Bütün geçmeleri bir damla yapıştırıcıyla sabitleyin.

## Tahminler ve sadeleştirmeler

- Ölçülü üç görünüş çizimi bulunamadı. Gövde kesitleri, burun kamburu, kanat veteri (kökte 1,28 m, uçta 0,56 m), kuyruk açısı (yataydan 40 derece) ve ana takım açıklığı eğik fotoğraflardan göz kararı oranlandı.
- Kanatta dihedral yok, kalınlık basılabilsin diye biraz fazla.
- Pervane 3 palalı ve 1,72 m çaplı alındı.
- Kanat başına bir askı, yeri yaklaşık.
- Karın altındaki kubbe, arka anten, hava girişleri, panel çizgileri ve kapakların yeri sadeleştirildi.
- Kuyruk köklerindeki kaide, yuva çevresinde duvar kalsın diye gerçektekinden belirgin.
- Burun tekeri baskı için sağ yarıda, merkezden 0,85 mm kaçıktır. İniş takımı kapakları yapılmadı.
- Tekerler ve aks gerçeğe göre biraz kalın.
- 016 numarasının önündeki yıl rakamları fotoğrafta kanadın arkasında kaldığı için yazılmadı.
- Bayrak, kokart, numara ve TEHLİKE yazısı yalnız renkli dosyalardadır.
- Firma logosu yok.

## Yeniden üretme

    python anka.py .
    blender --background --factory-startup --python anka_blender.py -- .

Python için `manifold3d` ve `numpy` gerekir. Stand yazısı Windows'taki Arial Bold'dan alınır.

## Kaynaklar

Fotoğraflar yalnız bakmak için kullanıldı, klasörde yok.

- Ölçüler: https://tusas.com/en/products/uav/operative-strategic-uav-systems/anka
- https://commons.wikimedia.org/wiki/File:ANKA_TUSAS.jpg
- https://commons.wikimedia.org/wiki/File:TAI_ANKA-S.jpg
- https://commons.wikimedia.org/wiki/File:TAI_ANKA-B.jpg
- https://commons.wikimedia.org/wiki/File:FRBR_160716_TAI_ANKA_01.jpg
- https://commons.wikimedia.org/wiki/File:TAI_Anka_Teknofest2021_(1).jpg ve (3)

## Emeği geçenler

Yapanlar: [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) ve [Slimoo-Official](https://github.com/Slimoo-Official).

## Lisans

Kod MIT (LICENSE), modeller ve görseller CC BY 4.0 (LICENSE-MODELS).
