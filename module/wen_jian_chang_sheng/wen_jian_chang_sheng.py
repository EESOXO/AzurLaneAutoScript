import re

from module.base.base import ModuleBase
from module.base.timer import Timer
from module.exception import GameNotRunningError, GameStuckError, TaskEnd
from module.logger import logger


class WenJianChangShengDaily(ModuleBase):
    """
    问剑长生 日常自动化脚本

    功能流程：
    1. 启动 app（使用配置中的包名）
    2. 等待登录/加载完成
    3. 执行日常循环（领取奖励、完成任务等）
    4. 任务完成后安排下次运行

    使用时请先：
    1. 在配置中设置正确的包名 (WenJianChangSheng_PackageName)
    2. 使用 dev_tools/button_extract.py 提取实际 UI 元素坐标
    """

    def run(self):
        """
        主入口：启动 app → 登录 → 日常循环
        """
        logger.hr('问剑长生 Daily Start', level=1)

        # --- 切换到新 app 的包名 ---
        original_package = self.device.package
        new_package = self.config.WenJianChangSheng_PackageName
        self.device.package = new_package
        logger.info(f'Switch package: {original_package} -> {new_package}')

        try:
            # 1. 启动 app
            self._app_ensure_start()

            # 2. 等待 app 加载完成
            self._wait_app_ready()

            # 3. 登录处理
            self._handle_login()

            # 4. 日常循环
            self._daily_loop()

            # 5. 安排下一次运行
            self.config.task_delay(server_update=True)
            logger.info('问剑长生 Daily finished')

        except GameNotRunningError:
            logger.warning('问剑长生 is not running, will restart')
            self.config.task_call('Restart')
            raise TaskEnd
        except Exception as e:
            logger.exception(e)
            logger.critical('问剑长生 daily task encountered an error')
            raise
        finally:
            # --- 恢复原始包名 ---
            self.device.package = original_package
            logger.info(f'Restore package: {original_package}')

    def _app_ensure_start(self):
        """
        确保 app 正在运行，如果未运行则启动。
        """
        if not self.device.app_is_running():
            logger.info('App is not running, starting now')
            self.device.app_start()
            self.device.sleep(15)
        else:
            logger.info('App is already running')

    def _wait_app_ready(self, timeout=60):
        """
        等待 app 加载完成。

        子类应重写此方法，通过检测特定 UI 元素来判断加载是否完成。
        当前使用固定等待作为 placeholder。

        Args:
            timeout: 超时秒数
        """
        logger.info(f'Waiting for app to be ready (timeout={timeout}s)')
        self.device.sleep(10)
        # TODO: 使用 self.appear(LOADING_COMPLETE_BUTTON, offset=(20, 20)) 等方式检测
        logger.info('App ready')

    def _handle_login(self):
        """
        处理登录流程。

        子类应重写此方法，处理：
        - 点击"开始游戏"
        - 处理公告弹窗
        - 处理更新提示
        - 点击"进入游戏"
        """
        logger.info('Handling login (placeholder)')

        click_timer = Timer(3, count=3).start()
        confirm_timer = Timer(5, count=5).start()

        while 1:
            self.device.screenshot()

            # TODO: 替换为实际的按钮检测
            # if self.appear(LOGIN_START_BUTTON, offset=(20, 20)):
            #     self.device.click(LOGIN_START_BUTTON)
            #     continue
            # if self.appear(CLOSE_POPUP, offset=(20, 20)):
            #     self.device.click(CLOSE_POPUP)
            #     continue

            # Placeholder: 固定等待后退出
            if confirm_timer.reached():
                logger.info('Login placeholder done')
                break

        logger.info('Login done')

    def _daily_loop(self):
        """
        日常循环主逻辑。

        子类应重写此方法，实现具体功能：
        - 领取每日奖励
        - 完成日常任务
        - 收集离线收益
        - 检查/购买商店物品
        """
        logger.info('Starting daily loop (placeholder)')

        # TODO: 替换为实际的日常操作
        # tasks = [
        #     ('collect_daily_reward', self._collect_daily_reward),
        #     ('complete_daily_missions', self._complete_daily_missions),
        #     ('collect_offline_income', self._collect_offline_income),
        # ]
        # for name, func in tasks:
        #     logger.hr(name, level=2)
        #     func()

        self.device.sleep(5)
        logger.info('Daily loop done')

    # ============ 日常子任务 (placeholder) ============

    def _collect_daily_reward(self):
        """领取每日奖励"""
        pass

    def _complete_daily_missions(self):
        """完成日常任务"""
        pass

    def _collect_offline_income(self):
        """收集离线收益"""
        pass



class WenJianChangShengDailyBilibili(WenJianChangShengDaily):
    def run(self):
        logger.hr('问剑长生 Bilibili Daily Start', level=1)

        original_package = self.device.package
        new_package = self.config.WenJianChangSheng_PackageNameBilibili
        self.device.package = new_package
        logger.info(f'Switch package: {original_package} -> {new_package}')

        try:
            self._app_ensure_start()
            self._wait_app_ready()
            self._handle_login()
            self._daily_loop()
            self.config.task_delay(server_update=True)
            logger.info('问剑长生 Bilibili Daily finished')
        except Exception as e:
            logger.exception(e)
            raise
        finally:
            self.device.package = original_package
            logger.info(f'Restore package: {original_package}')


if __name__ == '__main__':
    wjcs = WenJianChangShengDaily('alas', task='WenJianChangShengDaily')
    wjcs.run()
