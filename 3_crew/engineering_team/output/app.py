from accounts import Account
import gradio as gr

# Create a single account instance
account = Account("user123")

def deposit_funds(amount):
    success = account.deposit(float(amount))
    return "Deposit successful!" if success else "Deposit failed!"

def withdraw_funds(amount):
    success = account.withdraw(float(amount))
    return "Withdrawal successful!" if success else "Withdrawal failed!"

def buy_shares(symbol, quantity):
    success = account.buy_shares(symbol, int(quantity))
    return "Buy successful!" if success else "Buy failed!"

def sell_shares(symbol, quantity):
    success = account.sell_shares(symbol, int(quantity))
    return "Sell successful!" if success else "Sell failed!"

def portfolio_value():
    return f"Total portfolio value: ${account.get_portfolio_value():.2f}"

def profit_loss():
    return f"Profit/Loss: ${account.get_profit_loss():.2f}"

def holdings():
    return account.get_holdings()

def transaction_history():
    return account.get_transaction_history()

with gr.Blocks() as demo:
    gr.Markdown("# Trading Account Management System")
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### Deposit Funds")
            deposit_amount = gr.Textbox(label="Amount to Deposit")
            deposit_button = gr.Button("Deposit")
            deposit_output = gr.Textbox(label="Output")
            deposit_button.click(deposit_funds, inputs=deposit_amount, outputs=deposit_output)
        
        with gr.Column():
            gr.Markdown("### Withdraw Funds")
            withdraw_amount = gr.Textbox(label="Amount to Withdraw")
            withdraw_button = gr.Button("Withdraw")
            withdraw_output = gr.Textbox(label="Output")
            withdraw_button.click(withdraw_funds, inputs=withdraw_amount, outputs=withdraw_output)

    with gr.Row():
        with gr.Column():
            gr.Markdown("### Buy Shares")
            buy_symbol = gr.Textbox(label="Stock Symbol (e.g. AAPL)")
            buy_quantity = gr.Textbox(label="Quantity")
            buy_button = gr.Button("Buy")
            buy_output = gr.Textbox(label="Output")
            buy_button.click(buy_shares, inputs=[buy_symbol, buy_quantity], outputs=buy_output)

        with gr.Column():
            gr.Markdown("### Sell Shares")
            sell_symbol = gr.Textbox(label="Stock Symbol (e.g. AAPL)")
            sell_quantity = gr.Textbox(label="Quantity")
            sell_button = gr.Button("Sell")
            sell_output = gr.Textbox(label="Output")
            sell_button.click(sell_shares, inputs=[sell_symbol, sell_quantity], outputs=sell_output)

    gr.Markdown("### Get Portfolio Information")
    value_button = gr.Button("Get Portfolio Value")
    value_output = gr.Textbox(label="Portfolio Value")
    value_button.click(portfolio_value, outputs=value_output)

    profit_button = gr.Button("Get Profit/Loss")
    profit_output = gr.Textbox(label="Profit/Loss")
    profit_button.click(profit_loss, outputs=profit_output)

    holdings_button = gr.Button("Get Holdings")
    holdings_output = gr.Textbox(label="Holdings")
    holdings_button.click(holdings, outputs=holdings_output)

    transaction_button = gr.Button("Get Transaction History")
    transaction_output = gr.Textbox(label="Transactions")
    transaction_button.click(transaction_history, outputs=transaction_output)

demo.launch()