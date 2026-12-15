import os
import json
import re


def extract_num(s, ret=0):
    print(s)
    p = re.compile(r'(\d+)')
    search = p.search(s)
    if search:
        return int(search.groups()[0])
    else:
        return ret


def sort_children(path):
    conf = [path_to_dict(os.path.join(path,x)) for x in os.listdir(path)]
    for i in conf:
        i["name"] = i["name"] \
            .replace("_טו", "_יה") \
            .replace("_טז", "_יו") \
            .replace("_קטו", "_קיה") \
            .replace("_קטז", "_קיו") \
            .replace("כל המסכת", "אאכל המסכת") \
            .replace("פרק", "אאפרק")

    conf = sorted(conf, key=lambda conf: conf.get('name', 0), reverse=False)
    conf =sorted(conf, key=lambda conf: extract_num(conf["name"]))
    for i in conf:
        i["name"] = i["name"] \
            .replace("_יה", "_טו") \
            .replace("_יו", "_טז") \
            .replace("_קיה", "_קטו") \
            .replace("_קיו", "_קטז") \
            .replace("אאכל המסכת", "כל המסכת") \
            .replace("אאפרק", "פרק")

    return conf

def path_to_dict(path):
    d = {'name': os.path.basename(path)}
    if os.path.isdir(path):
        d['type'] = "directory"
        d['children'] = sort_children(path)
    else:
        d['type'] = "file"
    return d

# print (json.dumps(path_to_dict('.\\מאגר השאלות'), ensure_ascii=False))


def fs_tree(root):
    results = {}
    for (dirpath, dirnames, filenames) in os.walk(root):
        parts = dirpath.split(os.sep)
        curr = results
        for p in parts:
            curr[p]= filenames
    return results

# print (fs_tree(os.path.basename('.')))
filetree = {}

def print_settings(conf, curr_val = None):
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
        print("קובץ" + "\n" + conf["name"])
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
    json.dump(path_to_dict(os.path.dirname(os.path.realpath(__file__)) + "\\מאגר השאלות"), f, ensure_ascii=False, indent=10)
    f.close()

onSaveSettings()

onLoadSettings()