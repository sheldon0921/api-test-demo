# coding=utf-8
import os
from tests.login.httpclient import HttpClient
from tests.login.singletonHttpClient import SingletonHttpClient
from utils.readerIniFile import ReaderIniFile
from log.log import Logger
from utils.myTime import Mytime



class Enterprise(object):

    def __init__(self):
        """
            实例化日志对象和http请求对象,从配置文件中获取请求接口的域名；
        """
        self.mytime = Mytime()
        self.logger = Logger.Logger()
        # self.httpclient = HttpClient()
        self.httpclient = SingletonHttpClient.get_instance()
        # self.logger.info("url is: {0} ".format(self.consoleUrl))
        self.consoleUrl = ReaderIniFile.value(section="console_cyy_info", key="consoleUrl")

    def queryEnterprise(self, param):
        """
        查询企业接口
        :param param: 请求接口参数;
        :return: 企业列表接口返回的数据
        """
        url = "{0}/policy-api/api/enterprise/list".format(self.consoleUrl)
        res = self.httpclient.Post(url=url, json=param)
        if res.status_code == 200:
            return res.json()
        else:
            raise Exception('call query goods interface fail !', res.text)



if __name__ == '__main__':
    Enterprise().queryEnterprise()