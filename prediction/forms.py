from django import forms

class StockDataForm(forms.Form):
    date = forms.DateTimeField()
    open_price = forms.FloatField()
    high_price = forms.FloatField()
    low_price = forms.FloatField()
    close_price = forms.FloatField()
    adj_close_price = forms.FloatField()
    volume = forms.IntegerField()
    aggregated_sentiment = forms.IntegerField()
