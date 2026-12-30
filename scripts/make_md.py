import os
from text import Course, Speak

MD_PATH = os.path.join('..', 'md')
MDATA = {
  Course.InSearchOfMeaning: [
      ("Singles/2026_01_03", (Speak.Shchelin, Speak.Golub)),
      ("Singles/2026_01_05", (Speak.Shchelin, Speak.Golub)),
      ("Singles/2026_01_07", (Speak.Golub, Speak.Shchelin, Speak.Golub)),
      ("Singles/2026_01_09", (Speak.Shchelin, Speak.Golub)),
      ("Singles/2026_04_05", (Speak.Golub, Speak.Shchelin)),
      ("Season05/end-of-willpower", (Speak.Shchelin, Speak.Golub)),
      ("Season06/what-is-freedom", (Speak.Shchelin, Speak.Golub)),
      ("Season06/the-only-questtion", (Speak.Golub, Speak.Shchelin)),
      ("Season06/memory", (Speak.Shchelin, Speak.Golub)),
      ("Season06/the-price-of-non-existance", (Speak.Shchelin, Speak.Golub)),
      ("Season06/uprazdenenie-blagovremenie", (Speak.Golub, Speak.Shchelin)),
      ("Season06/credit-or-gift", (Speak.Shchelin, Speak.Golub)),
      ("Season06/eros", (Speak.Golub, Speak.Shchelin)),
      ("Season06/family", (Speak.Golub, Speak.Shchelin)),
      ("Season06/vybor-benedikta", (Speak.Shchelin, Speak.Golub)),
      ("Season06/yazyk-vechnosti", (Speak.Shchelin, Speak.Golub)),
      ("Season07/mnogogreshnyi", (Speak.Golub, Speak.Shchelin)),
      ("Season07/turetskyi-fortel", (Speak.Golub, Speak.Shchelin)),
  ],
  Course.Golub: [
      ("2026_10_28", (Speak.Golub, Speak.Bondarenko, Speak.Shchelin)),
      ("2026_11_13", (Speak.Golub, Speak.Shchelin)),
      ("2026_12_02", (Speak.Shchelin, Speak.Golub)),
      ("2026_12_15", (Speak.Golub, Speak.POstrovsky, Speak.Shchelin)),
      ("2026_12_21", (Speak.Shchelin, Speak.ASavateev, Speak.Golub)),
      ("2026_12_29", (Speak.Golub, Speak.Shchelin)),
  ],
  Course.NamingTheSelfEvident: [
      ("2026_02_27", (Speak.ShchelinEn, Speak.Hall_J)),
      ("2026_02_28", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_01", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_02", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_03", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_04", (Speak.ShchelinEn, Speak.Hall_J)),
      ("2026_03_05", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_06", (Speak.ShchelinEn, Speak.Heers_J)),
      ("2026_03_09", (Speak.Pageau, Speak.ShchelinEn)),
      ("2026_03_12", (Speak.ShchelinEn, Speak.Rohlin)),
      ("2026_03_15", (Speak.ShchelinEn, Speak.Pageau)),

      ("2026_03_17", (Speak.ShchelinEn, Speak.Rohlin)),
      ("2026_03_24", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_03_31", (Speak.Hall_J, Speak.ShchelinEn)),
      ("2026_04_17", (Speak.Heers_J, Speak.ShchelinEn)),
      ("2026_04_23", (Speak.ShchelinEn, Speak.Heers_J)),
      ("2026_04_30", (Speak.ShchelinEn, Speak.Heers_J)),
      ("2026_05_08", (Speak.Heers_J, Speak.ShchelinEn)),
      ("2026_05_15", (Speak.Heers_J, Speak.ShchelinEn)),
  ],
  Course.Shelest: [
      ("2025_12_01", (Speak.Shelest, Speak.Shchelin)),
      ("2025_12_22", (Speak.Shchelin, Speak.Shelest)),
      ("2026_01_19", (Speak.Shchelin, Speak.Shelest)),
      ("2026_02_16", (Speak.Shchelin, Speak.Shelest)),
      ("2026_03_19", (Speak.Shchelin, Speak.Shelest)),
      ("2026_04_14", (Speak.Shchelin, Speak.Shelest)),
      ("2026_05_22", (Speak.Shelest, Speak.Shchelin)),
      ("2026_06_16", (Speak.Shelest, Speak.Shchelin)),
      ("2026_07_13", (Speak.Shelest, Speak.Shchelin)),
      ("2026_08_18", (Speak.Shelest, Speak.Shchelin)),
      ("2026_09_07", (Speak.Shchelin, Speak.Shelest)),
      ("2026_10_12", (Speak.Shelest, Speak.Shchelin)),
      ("2026_11_09", (Speak.Shelest, Speak.Shchelin)),
      ("2026_12_08", (Speak.Shelest, Speak.Shchelin)),
  ],
  Course.Dudnik: [
      ("2025_12_19", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_01_23", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_02_09", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_03_13", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_04_24", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_05_29", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_07_08", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_08_15", (Speak.Shchelin, Speak.Dudnik)),
      ("2026_11_27", (Speak.Dudnik, Speak.Shchelin)),
  ],
  Course.Panchenko: [
      ("2025_12_04_1", (Speak.Panchenko, Speak.Shchelin)),
      ("2025_12_04_2", (Speak.Panchenko, Speak.MShevchenko, Speak.Shchelin)),
      ("2026_02_25", (Speak.Shchelin, Speak.Panchenko)),
      ("2026_06_22", (Speak.Panchenko, Speak.Shchelin)),
  ],
  Course.Singles: [
      ("2025_12_07", (Speak.Shchelin, Speak.PAndreev)),
      ("2026_01_27", (Speak.Shchelin, Speak.NArutunov)),
      ("2026_02_01", (Speak.Shchelin, Speak.DEvstafiev)),
      ("2026_02_10", (Speak.Shchelin, Speak.AIvanchenko)),
      ("2026_03_18", (Speak.Shchelin, Speak.DZlobin)),
      ("2026_04_30", (Speak.Shchelin, Speak.APivovarov)),
      ("2026_06_15", (Speak.Shchelin, Speak.APredelin)),
      ("2026_06_27", (Speak.Shchelin, Speak.NArtemieva)),
      ("2026_07_10", (Speak.Shchelin, Speak.ABabaev)),
      ("2026_09_03", (Speak.Bondarenko, Speak.Shchelin, Speak.Golub)),
      ("2026_09_19", (Speak.Shchelin, Speak.AMorozov, Speak.AFedorov)),
      ("2026_11_01", (Speak.Shchelin, Speak.FKalacheva, Speak.VKaryagin)),
      ("2026_11_19", (Speak.NRubnshtein, Speak.Shchelin)),
  ],
  Course.Safarov: [
      ("2025_12_23", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_01_06", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_02_03", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_03_11", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_03_31", (Speak.RSafarov, Speak.Shchelin)),
      ("2026_04_26", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_05_26", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_07_01", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_07_29", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_08_25", (Speak.Shchelin, Speak.RSafarov)),
      ("2026_10_20", (Speak.RSafarov, Speak.Shchelin)),
      ("2026_11_25", (Speak.RSafarov, Speak.Shchelin)),
      ("2026_12_29", (Speak.RSafarov, Speak.Shchelin)),
  ],
  Course.Uralov: [
      ("2026_01_15", (Speak.Kniazev, Speak.Chadaev, Speak.Shchelin, Speak.Shchelin, Speak.Chadaev, Speak.Uralov)),
      ("2026_02_19", (Speak.Kniazev, Speak.Shchelin, Speak.Uralov, Speak.Chadaev, Speak.Shchelin, Speak.Uralov, Speak.Kniazev)),
      ("2026_03_19", (Speak.Shchelin, Speak.Kniazev, Speak.Uralov, Speak.Kniazev, Speak.Chadaev, Speak.Shchelin, Speak.Uralov)),
      ("2026_04_16", (Speak.Shchelin, Speak.Kniazev, Speak.Uralov, Speak.Shchelin, Speak.Chadaev, Speak.Uralov, Speak.Kniazev)),
      ("2026_05_14", (Speak.Chadaev, Speak.Shchelin, Speak.Shchelin, Speak.Chadaev, Speak.Uralov, Speak.Kniazev)),
      ("2026_06_25", (Speak.Kniazev, Speak.Shchelin, Speak.Uralov, Speak.Kniazev, Speak.Chadaev, Speak.Uralov)),
      ("2026_07_30", (Speak.Shchelin, Speak.Chadaev, Speak.Shchelin, Speak.Chadaev, Speak.Uralov, Speak.Kniazev)),
      ("2026_09_17", (Speak.Chadaev, Speak.Shchelin, Speak.Uralov, Speak.Shchelin, Speak.Chadaev, Speak.Chadaev, Speak.Kniazev)),
      ("2026_11_19", (Speak.Kniazev, Speak.Chadaev, Speak.Uralov, Speak.Shchelin)),
  ],
  Course.Tkachev: [
      ("2025_12_13", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_01_04", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_01_17", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_02_14", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_03_13", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_03_27", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_04_03", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_04_23", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_05_01", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_06_19", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_06_26", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_07_03", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_08_13", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_08_14", (Speak.Shchelin, Speak.ATkachev)),
      ("2026_08_21", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_08_29", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_10_23", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_10_30", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_12_04", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_12_11", (Speak.ATkachev, Speak.Shchelin)),
      ("2026_12_18", (Speak.ATkachev, Speak.Shchelin)),
  ],
  Course.Sputnik: [
      ("2025_12_14", (Speak.Shchelin, Speak.POstrovsky, Speak.PUvarova)),
      ("2026_01_19", (Speak.PUvarova, Speak.POstrovsky, Speak.Shchelin)),
      ("2026_02_16", (Speak.Shchelin, Speak.POstrovsky, Speak.PUvarova)),
      ("2026_03_16", (Speak.POstrovsky, Speak.Shchelin, Speak.PUvarova)),
      ("2026_04_20", (Speak.POstrovsky, Speak.Shchelin, Speak.PUvarova)),
  ],
  Course.Chernov: [
      ("2026_03_18", (Speak.Shchelin, Speak.Chernov)),
      ("2026_04_06", (Speak.Shchelin, Speak.Chernov)),
  ],
  Course.Mash: [
      ("2026_05_21", (Speak.Izotov, Speak.Shchelin, Speak.OrlovSm)),
      ("2026_09_03", (Speak.Shchelin, Speak.Izotov, Speak.OrlovSm)),
      ("2026_10_26", (Speak.OrlovSm, Speak.Izotov, Speak.Shchelin)),
  ],
  Course.Sobolev: [
      ("2026_07_18", (Speak.Shchelin, Speak.Sobolev)),
  ],
  Course.Latynina: [
      ("2026_01_25", (Speak.Shchelin, Speak.Latynina)),
      ("2026_06_03", (Speak.Shchelin, Speak.Latynina)),
      ("2026_07_27", (Speak.Shchelin, Speak.Latynina)),
      ("2026_10_19", (Speak.Latynina, Speak.Shchelin)),
  ],
  Course.Rtvi: [
      ("2026_09_08", (Speak.Shchelin, Speak.VKuchushev)),
      ("2026_10_25", (Speak.VKuchushev, Speak.Shchelin)),
      ("2026_11_15", (Speak.VKuchushev, Speak.Shchelin)),
      ("2026_12_20", (Speak.VKuchushev, Speak.Shchelin)),
  ],
  Course.Metametrica: [
      ("2026_11_26", (Speak.Shchelin, Speak.NDanuk)),
  ],
  Course.Avrora: [
      ("2026_06_26", (Speak.Shchelin, Speak.FBirukov)),
      ("2026_12_01", (Speak.FBirukov, Speak.STsvetaev, Speak.Shchelin)),
  ],
}


def proc_md(in_file, out_file, speakers):
    print(in_file)
    body = open(in_file, "rt", encoding="utf-8").read()
    for i, speaker in enumerate(speakers):
        body = body.replace("SPK_{}:".format(i), "{}:".format(speaker))

    out_path = os.path.dirname(out_file)
    os.makedirs(out_path, exist_ok=True)
    with open(out_file, "wt", encoding="utf-8") as out:
        out.write(body)


def podcast(folder):
    data = MDATA[folder]
    path = os.path.join(MD_PATH, folder)
    out_path = os.path.join("build", folder)

    for name, speakers in data:
        proc_md(
          os.path.join(path, name + ".md"),
          os.path.join(out_path, name + ".md"),
          speakers
        )


def main():
    podcast(Course.Shelest)
    podcast(Course.Panchenko)
    podcast(Course.Singles)
    podcast(Course.Dudnik)
    podcast(Course.Safarov)
    podcast(Course.Uralov)
    podcast(Course.Tkachev)
    podcast(Course.InSearchOfMeaning)
    podcast(Course.Sputnik)
    podcast(Course.NamingTheSelfEvident)
    podcast(Course.Chernov)
    podcast(Course.Mash)
    podcast(Course.Sobolev)
    podcast(Course.Latynina)
    podcast(Course.Rtvi)
    podcast(Course.Golub)
    podcast(Course.Metametrica)
    podcast(Course.Avrora)


if __name__ == '__main__':
    main()
