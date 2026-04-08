"""
🏦 Project 3 - Milestone 1: The Lending Machine
你需要在这里徒手撸一个极简版的 Aave 结算引擎。
"""

class AaveMock:
    def __init__(self, liquidation_threshold=0.8):
        self.collateral_usdc = 0.0  # 用户存入的法币本金
        self.borrowed_eth = 0.0     # 用户借出去的波动资产
        self.lt = liquidation_threshold  # 清算红线，例如 0.8
        self.is_liquidated = False  # 清算标志位
        
    def deposit(self, usdc_amount):
        """ 补充抵押物（充值） """
        pass
    
    def borrow(self, eth_amount, current_eth_price):
        """
        借钱。
        【关键断言】：你必须先计算如果借出这笔钱，Health Factor 会不会低于 1.0？
        如果是，直接 Raise 报错，不允许借出！
        """
        pass
        
    def get_health_factor(self, current_eth_price):
        """
        上帝视角的结算探测器。
        返回当前的健康因子。公式请参考：Project3_Delta_Neutrality_Patterns.md
        """
        return 999.0 # Placeholder
        
    def check_liquidation(self, current_eth_price):
        """
        每一分钟都被系统调用的体检机。
        如果在当前价格下 Health Factor < 1.0，
        则将 self.is_liquidated 设为 True，清空 collateral_usdc（被清算人没收）。
        """
        pass
