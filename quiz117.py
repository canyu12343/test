class phone:
   __is_5g_enable = True

   def __check_5g(self):
       if self.__is_5g_enable  :
           print("5G开启")
       else:
           print("5g关闭,使用4g")

   def call_by_5g(self):
       self.__check_5g()
       print("谈话结束")

phone1 = phone()
phone1.call_by_5g()


