import json
from data_define import Record
class FileRedaer:
    def read_date(self) -> list[Record]:
        pass

class TextFileReader(FileRedaer):
    def __init__(self,path):
        self.path =  path

    def read_date(self) -> list[Record]:
        f = open(  self.path,"r",encoding="UTF-8")
        record_list =[]
        for line in f.readlines():
           data_list = line.strip().split(",")
           record = Record(data_list[0],data_list[1],int(data_list[2]),data_list[3])
           record_list.append(record)
        f.close()
        return record_list
class JsonFileReader:
    def __init__(self,path):
        self.path =  path

    def read_date(self) -> list[Record]:
        f = open(  self.path,"r",encoding="UTF-8"      )
        record_list:list[Record] =[]
        for line in f.readlines():
            data_dict = json.loads(line)
            record = Record(data_dict["date"],data_dict["order_id"],int(data_dict["money"]),data_dict["province"])
            record_list.append(record)
        f.close()
        return record_list


if __name__ == "__main__":
    text_file_reader = TextFileReader("D:/2011年1月销售数据.txt")
    json_file_reader = JsonFileReader ("D:/2011年2月销售数据JSON.txt")
    list1 = text_file_reader.read_date()
    list2 =json_file_reader.read_date()
    for l in list1:
        print(l)
