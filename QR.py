import qrcode
upi_id=input("Enter your upi id")
#defining the payment based on url on the upi id and the payment app

phone_pay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=8696'
paytm_pay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=8696'
google_pay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=8696'

phone_qr=qrcode.make(phone_pay_url)
google_qr=qrcode.make(google_pay_url)
paytm_qr=qrcode.make(paytm_pay_url)


#save the qr code
phone_qr.save('phone_pay_qr.jpg')
# paytm_qr.save('paytm_qr.jpg')
# google_qr.save('google_qr.jpg')

#SO DISPLY THE QR CODE
phone_qr.show()
google_qr.show()
paytm_qr.show()