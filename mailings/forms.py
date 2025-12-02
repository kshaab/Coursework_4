from django import forms

from mailings.models import Email, Recipient, Mailing


class StyleFormMixin:
    fields: dict[str, forms.Field]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        field_styles = {
            "subject": "Тема письма",
            "message": "Письмо",
            "email": "Электронная почта",
            "full_name": "Введите ФИО",
            "comment": "Введите комментарий",
            "first_send": "Дата и время первой отправки",
            "last_send": "Дата и время окончания отправки",
            "status": "Статус рассылки",
            "recipients": "Получатели",
        }
        for name, placeholder in field_styles.items():
            if name in self.fields:
                self.fields[name].widget.attrs.update({"class": "form-control", "placeholder": placeholder})


class EmailForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Email
        fields = "__all__"
        exclude = ("owner",)


class RecipientsForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Recipient
        fields = "__all__"
        exclude = ("owner",)


class MailingForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = Mailing
        fields = "__all__"
        exclude = ("owner",)

    def clean(self):
        cleaned = super().clean()
        if cleaned["first_send"] > cleaned["last_send"]:
            raise forms.ValidationError("Дата начала не может быть позже даты окончания")
        return cleaned

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("users")
        super().__init__(*args, **kwargs)
        self.fields["email"].queryset = Email.objects.filter(owner=user)
        self.fields["recipients"].queryset = Recipient.objects.filter(owner=user)

