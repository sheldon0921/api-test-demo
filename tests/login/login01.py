import requests
import pytest
from utils.readerIniFile import ReaderIniFile
from log.log import Logger


class Login():

    # 登录管理后台
    @staticmethod
    def loginConsole():
        """
        登录管理后台
        :return: 登录成功，返回msg信息
        """
        logger = Logger.Logger()
        auth_headers = dict()

        # 从配置文件读取
        consoleUrl = ReaderIniFile.value(section="console_cyy_info", key="consoleBaseUrl")
        username = ReaderIniFile.value(section="console_cyy_info", key="username")
        password = ReaderIniFile.value(section="console_cyy_info", key="password")
        header = {
            "Content-Type": "application/json",
            "Content-Length": "50",
        }

        # 登录接口参数拼接
        data = { "username": username,"password": password}
        loginURL = '{0}/policy-api/api/login'.format(consoleUrl)
        logger.info('console login url: {0}'.format(loginURL))
        response = requests.post(url=loginURL, json=data)
        logger.info(response.text)
        auth_headers['authorization'] = response.json()["data"]["token"]
        # 登录成功返回msg
        if response.status_code == 200:
            return auth_headers
        else:
            raise Exception("Login fail!", response.text)

    @staticmethod
    def loginConsole1():
        """
        登录管理后台
        :return: 登录成功，返回Token信息
        """
        logger = Logger.Logger()
        auth_headers = dict()
        # 从配置文件读取
        consoleUrl = ReaderIniFile.value(section="console_cyy_info", key="consoleBaseUrl")
        username = ReaderIniFile.value(section="console_cyy_info", key="username")
        password = ReaderIniFile.value(section="console_cyy_info", key="password")
        # 登录接口参数拼接
        data = { "username": username,"password": password}
        loginURL = '{0}/policy-api/api/login'.format(consoleUrl)
        logger.info('console login url: {0}'.format(loginURL))
        response = requests.post(url=loginURL, json=data)
        logger.info(response.text)
        # 登录成功返回token
        if response.status_code == 200:
            try:
                loginData = response.json()
                roleId = loginData["data"]["id"]
                getTokenParam = {"id":roleId }
                getTokenUrl = '{0}/get-token'.format(consoleUrl)
                getTokenRes = requests.post(url=getTokenUrl, json=getTokenParam)
                token = getTokenRes.json()["data"]["token"]
                # auth_headers['Auth-Token'] = loginData['data']['token']
                auth_headers['authorization'] = token
                logger.info("Login Console Success!")
                return auth_headers
            except Exception:
                raise Exception("Login console fail!", response.text)
        else:
            raise Exception("Login console fail!", response.text)



if __name__ == '__main__':
    print( Login.loginConsole())
    # Login.loginConsole()

