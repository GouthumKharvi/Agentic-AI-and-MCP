import unittest
from unittest.mock import patch
from datetime import datetime
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account("test123", 1000.0)
    
    def test_initialization(self):
        self.assertEqual(self.account.account_id, "test123")
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(self.account.portfolio, {})
        self.assertEqual(len(self.account.transactions), 0)
        self.assertEqual(self.account.initial_deposit, 1000.0)
    
    def test_deposit_positive(self):
        result = self.account.deposit(500.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 1500.0)
        self.assertEqual(len(self.account.transactions), 1)
    
    def test_deposit_negative(self):
        result = self.account.deposit(-100.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(len(self.account.transactions), 0)
    
    def test_withdraw_sufficient(self):
        result = self.account.withdraw(500.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 500.0)
        self.assertEqual(len(self.account.transactions), 1)
    
    def test_withdraw_insufficient(self):
        result = self.account.withdraw(1500.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(len(self.account.transactions), 0)
    
    def test_withdraw_negative(self):
        result = self.account.withdraw(-100.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(len(self.account.transactions), 0)
    
    @patch('accounts.get_share_price', return_value=150.0)
    def test_buy_shares_success(self, mock_price):
        result = self.account.buy_shares('AAPL', 2)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 700.0)
        self.assertEqual(self.account.portfolio, {'AAPL': 2})
        self.assertEqual(len(self.account.transactions), 1)
    
    @patch('accounts.get_share_price', return_value=150.0)
    def test_buy_shares_insufficient_funds(self, mock_price):
        result = self.account.buy_shares('AAPL', 10)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(self.account.portfolio, {})
        self.assertEqual(len(self.account.transactions), 0)
    
    @patch('accounts.get_share_price', return_value=150.0)
    def test_sell_shares_success(self, mock_price):
        self.account.buy_shares('AAPL', 4)
        result = self.account.sell_shares('AAPL', 2)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 400.0 + 300.0)
        self.assertEqual(self.account.portfolio, {'AAPL': 2})
        self.assertEqual(len(self.account.transactions), 2)
    
    @patch('accounts.get_share_price', return_value=150.0)
    def test_sell_shares_insufficient(self, mock_price):
        self.account.buy_shares('AAPL', 2)
        result = self.account.sell_shares('AAPL', 3)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 700.0)
        self.assertEqual(self.account.portfolio, {'AAPL': 2})
        self.assertEqual(len(self.account.transactions), 1)
    
    @patch('accounts.get_share_price', return_value=150.0)
    def test_portfolio_value(self, mock_price):
        self.account.buy_shares('AAPL', 2)
        self.account.buy_shares('TSLA', 1)
        self.assertEqual(self.account.get_portfolio_value(), 2*150.0 + 1*250.0)
    
    def test_total_assets(self):
        self.assertEqual(self.account.get_total_assets(), 1000.0)
    
    def test_profit_loss(self):
        self.account.deposit(500.0)
        self.assertEqual(self.account.get_profit_loss(), 500.0)
    
    def test_get_holdings(self):
        self.account.buy_shares('AAPL', 2)
        holdings = self.account.get_holdings()
        self.assertEqual(holdings, {'AAPL': 2})
        holdings['AAPL'] = 5  # Should not affect original
        self.assertEqual(self.account.portfolio, {'AAPL': 2})
    
    def test_transaction_history(self):
        self.account.deposit(500.0)
        history = self.account.get_transaction_history()
        self.assertEqual(len(history), 1)
        history.append({})  # Should not affect original
        self.assertEqual(len(self.account.transactions), 1)

class TestSharePrice(unittest.TestCase):
    def test_get_share_price(self):
        self.assertEqual(get_share_price('AAPL'), 150.0)
        self.assertEqual(get_share_price('TSLA'), 250.0)
        self.assertEqual(get_share_price('GOOGL'), 120.0)
        self.assertEqual(get_share_price('UNKNOWN'), 0.0)

if __name__ == '__main__':
    unittest.main()