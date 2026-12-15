import os
import json
import re

# תיקיות להחרגה
exep = ("media")


subjects_order ={
    "שס":1,
    "שו''ע":2,
    "משנה ברורה":3,
    "משניות":4,
    "על התורה":5,
    "תלמוד ירושלמי":6,
    "עניינים":100,
    "media":10000
}

def extract_num(s, ret=0):
    # print(s)
    p = re.compile(r'(\d+)')
    search = p.search(s)
    if search:
        return int(search.groups()[0])
    else:
        return ret


def order_subjects(path):
    print(path)
    print(subjects_order.get(path))
    return subjects_order.get(path)
def sort_children(path):
    conf = [path_to_dict(os.path.join(path, x)) for x in os.listdir(path)]

    for i in conf:
        if i["name"] in exep:
            conf.remove(i)
        i["name"] = i["name"] \
            .replace("_טו", "_יה") \
            .replace("_טז", "_יו") \
            .replace("_קטו", "_קיה") \
            .replace("_רטו", "_ריה", ) \
            .replace("_שטו", "_שיה", ) \
            .replace("_תטו", "_תיה", ) \
            .replace("_תקטו", "_תקיה", ) \
            .replace("_תרטו", "_תריה", ) \
            .replace("_תשטו", "_תשיה", ) \
            .replace("_תתטו", "_תתיה", ) \
            .replace("_קטז", "_קיו", ) \
            .replace("_רטז", "_ריו", ) \
            .replace("_שטז", "_שיו", ) \
            .replace("_תטז", "_תיו", ) \
            .replace("_תקטז", "_תקיו", ) \
            .replace("_תרטז", "_תריו", ) \
            .replace("_תשטז", "_תשיו", ) \
            .replace("_תתטז", "_תתיו", ) \
            .replace("_שדמ", "_שמד", ) \
            .replace("_רחצ", "_רצח", ) \
            .replace("_תרחצ", "_תרצח", ) \
            .replace("_ערב", "_רעב", ) \
            .replace("_ערה", "_רעה", ) \
            .replace("כל המסכת", "אאכל המסכת") \
            .replace("פרק", "אאפרק")
        # .replace("_ער", "_רע",) \
        if i["name"].endswith("_ער.txt"):
            i["name"] = i["name"].replace("_ער", "_רע")

    conf = sorted(conf, key=lambda conf: conf.get('name', 0), reverse=False)
    conf = sorted(conf, key=lambda conf: extract_num(conf["name"]))
    for i in conf:
        if i is not None:
            i["name"] = i["name"] \
                .replace("_יה", "_טו") \
                .replace("_יו", "_טז") \
                .replace("_קיה", "_קטו") \
                .replace("_ריה", "_רטו") \
                .replace("_שיה", "_שטו") \
                .replace("_תיה", "_תטו") \
                .replace("_תקיה", "_תקטו") \
                .replace("_תריה", "_תרטו") \
                .replace("_תשיה", "_תשטו") \
                .replace("_תתיה", "_תתטו") \
                .replace("_קיו", "_קטז") \
                .replace("_ריו", "_רטז") \
                .replace("_שיו", "_שטז") \
                .replace("_תיו", "_תטז") \
                .replace("_תקיו", "_תקטז") \
                .replace("_תריו", "_תרטז") \
                .replace("_תשיו", "_תשטז") \
                .replace("_תתיו", "_תתטז") \
                .replace("_שמד", "_שדמ") \
                .replace("_רצח", "_רחצ") \
                .replace("_תרצח", "_תרחצ") \
                .replace("_רעב", "_ערב") \
                .replace("_רעה", "_ערה") \
                .replace("אאכל המסכת", "כל המסכת") \
                .replace("אאפרק", "פרק")
        if i["name"].endswith("_רע.txt"):
            i["name"] = i["name"].replace("_רע", "_ער", )
        # if "_רע" in i["name"]:
        #     print(i["name"])
    return conf


def path_to_dict(path: str):
    d = {'name': os.path.basename(path)}
    if os.path.isdir(path):
        d['type'] = "directory"
        d['children'] = sort_children(path)
    else:
        # השורה הבאה נועדה כדי שכאשר המאגר נטען יסתדרו טו טז במקומם ולא אחרי ט
        os.rename(path, path.replace(path.split("\\")[-1], path.split("\\")[-1]
                                     .replace(" ", "_")
                                     .replace("_יה", "_טו") \
                                     .replace("_יו", "_טז") \
                                     .replace("_קיה", "_קטו") \
                                     .replace("_ריה", "_רטו") \
                                     .replace("_שיה", "_שטו") \
                                     .replace("_תיה", "_תטו") \
                                     .replace("_תקיה", "_תקטו") \
                                     .replace("_תריה", "_תרטו") \
                                     .replace("_תשיה", "_תשטו") \
                                     .replace("_תתיה", "_תתטו") \
                                     .replace("_קיו", "_קטז") \
                                     .replace("_ריו", "_רטז") \
                                     .replace("_שיו", "_שטז") \
                                     .replace("_תיו", "_תטז") \
                                     .replace("_תקיו", "_תקטז") \
                                     .replace("_תריו", "_תרטז") \
                                     .replace("_תשיו", "_תשטז") \
                                     .replace("_תתיו", "_תתטז") \
                                     .replace("_שמד", "_שדמ") \
                                     .replace("_רצח", "_רחצ") \
                                     .replace("_תרצח", "_תרחצ") \
                                     .replace("_רעב", "_ערב") \
                                     .replace("_רעה", "_ערה")))
        if path.endswith("_רע.txt"):
            os.rename(path, path.replace(path.split("\\")[-1], path.split("\\")[-1].replace("_רע", "_ער", )))
        d['type'] = "file"
        if "דף" in os.path.basename(path):
            os.rename(path, path.replace(path.split("\\")[-1], path.split("\\")[-1].replace("דף", path.split("\\")[-2][2:path.split("\\")[-2].find("%")])))
    return d


# print (json.dumps(path_to_dict('.\\מאגר השאלות'), ensure_ascii=False))


def fs_tree(root):
    results = {}
    for (dirpath, dirnames, filenames) in os.walk(root):
        parts = dirpath.split(os.sep)
        curr = results
        for p in parts:
            curr[p] = filenames
    return results


# print (fs_tree(os.path.basename('.')))
filetree = {}


def print_settings(conf, curr_val=None):
    # print(type(conf))
    # print(conf)
    # for i in conf.keys():
    #     if i == "name":
    #         print(conf[i])
    # if type(conf) == str:
    #     print("סטרינג" + conf)
    if type(conf) == list:
        # print(conf)
        # for i in conf:
        #     i["name"] = i["name"]\
        #         .replace("_טו", "_יה") \
        #         .replace("_טז", "_יו") \
        #         .replace("_קטו", "_קיה") \
        #         .replace("_קטז", "_קיו") \
        #         .replace("כל המסכת", "אאכל המסכת") \
        #         .replace("פרק", "אאפרק")
        #
        # conf = sorted(conf, key=lambda conf: conf.get('name', 0), reverse=False)
        # for i in conf:
        #     i["name"] = i["name"]\
        #             .replace("_יה", "_טו") \
        #             .replace("_יו", "_טז") \
        #             .replace("_קיה", "_קטו") \
        #             .replace("_קיו", "_קטז") \
        #             .replace("אאכל המסכת", "כל המסכת") \
        #             .replace("אאפרק", "פרק")
        for i in conf:
            print_settings(i)
    elif conf["type"] == "directory":
        # print("תיקייה" + "\n" + conf["name"])
        print_settings(conf['children'])
    elif conf['type'] == "file":
        # print("קובץ" + "\n" + conf["name"])
        pass


def onLoadSettings():
    settings = open("repo_struct.json", "r")
    conf = json.load(settings)
    # A ={"fff":"sdd"}
    # A.items()
    print(type(conf))
    print_settings(conf)
    # for i in conf.keys():
    #     if i == "name":
    #         print(conf[i])
    #
    #
    # print(conf)
    # break
    # settingsFile_name = os.path.basename(settingsFile)


def onSaveSettings():
    f = open("repo_struct.json", "w")
    j = path_to_dict(os.path.dirname(os.path.realpath(__file__)) + "\\מאגר השאלות")
    childes = j["children"]
    schildes = sorted(childes, key=lambda child: order_subjects(child.get('name')), reverse=False)
    j["children"] = schildes
    json.dump(j, f, ensure_ascii=False,
              indent=10)
    f.close()


onSaveSettings()

onLoadSettings()
