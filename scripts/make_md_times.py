import os
from text import Course, Speak

MD_PATH = os.path.join('..', 'md_times')
MDATA = {
  Course.InSearchOfMeaning: [
      "Season07/xvii",
      "Season07/minin-and-pozharsky",
      "Season07/na-panov-ne-nadejtes",
      "Season07/petr-mogyla",
      "Season07/tragicheskii-getman",
      "Season07/knyazhestvo",
      "Season07/vera-ili",
  ],
}


def split_sent(line):
    return line.replace('. ', '.\n').replace('! ', '!\n').replace('? ', '?\n')


def proc_md(in_file, out_file):
    print(in_file)
    lines = []

    for line in open(in_file, "rt", encoding="utf-8").read().splitlines():

        if line.startswith('**'):

            if " Голуб" in line:
                lines.append("**Е.Голуб:**")
            elif " Евгений:**" in line:
                lines.append("**Е.Голуб:**")
            elif " Щелин" in line:
                lines.append("**П.Щелин:**")
            elif " Павел:**" in line:
                lines.append("**П.Щелин:**")

            items = line.split('** ')
            if len(items) == 2:
                lines.append('\n')
                lines.append(split_sent(items[-1]) + '\n')

        elif line.startswith('00:'):
            if " Голуб" in line:
                lines.append("\n**Е.Голуб:**\n")
            elif " Щелин" in line:
                lines.append("\n**П.Щелин:**\n")

        elif not line:
            lines.append('\n')

        else:
            lines.append(split_sent(line) + '\n')

    out_path = os.path.dirname(out_file)
    os.makedirs(out_path, exist_ok=True)
    with open(out_file, "wt", encoding="utf-8") as out:
        out.write(''.join(lines))


def podcast(folder):
    data = MDATA[folder]
    path = os.path.join(MD_PATH, folder)
    out_path = os.path.join("build", folder)

    for name in data:
        proc_md(
          os.path.join(path, name + ".md"),
          os.path.join(out_path, name + ".md")
        )


def main():
    podcast(Course.InSearchOfMeaning)


if __name__ == '__main__':
    main()
