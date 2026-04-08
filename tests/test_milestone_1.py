import pytest
from src.aave_mock import AaveMock

def test_aave_healthy_borrow():
    engine = AaveMock(liquidation_threshold=0.8)
    # 存入 10000 刀
    engine.deposit(10000)
    
    # 币价 2000 刀时，借出 2 个 ETH（相当于借出 4000 刀负债）
    engine.borrow(2.0, current_eth_price=2000)
    
    # Health Factor = (10000 * 0.8) / 4000 = 8000 / 4000 = 2.0
    hf = engine.get_health_factor(current_eth_price=2000)
    assert hf == 2.0
    assert engine.is_liquidated == False

def test_aave_overborrow_rejection():
    engine = AaveMock(liquidation_threshold=0.8)
    engine.deposit(10000)
    
    # 试图借出价值 9000 刀的以太坊 (此时大盘 2000刀，需借 4.5 个)
    # 9000 超过了 10000 * 0.8 = 8000 的极值
    with pytest.raises(Exception):
        engine.borrow(4.5, current_eth_price=2000)

def test_aave_liquidation_cascade():
    engine = AaveMock(liquidation_threshold=0.8)
    engine.deposit(10000)
    
    # 健康借款：借 3个 ETH (目前市价 2000，负债 6000 刀)
    engine.borrow(3.0, current_eth_price=2000)
    hf = engine.get_health_factor(2000)
    assert hf > 1.0 # 8000 / 6000 = 1.33
    
    # 👿 白天鹅出现了！(以太坊狂涨)
    # 以太坊从 2000 暴涨到了 3000！
    # 你的负债变成了 3.0 * 3000 = 9000 刀
    # 此时 Health Factor = 8000 / 9000 = 0.88 < 1.0
    
    engine.check_liquidation(current_eth_price=3000)
    assert engine.is_liquidated == True
    # 连环爆仓导致你的本金归零
    assert engine.collateral_usdc == 0.0
