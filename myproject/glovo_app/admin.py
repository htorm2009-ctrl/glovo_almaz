from django.contrib import admin
from .models import (UserProfile, Category, Store, Contact,
                     Address, StoreMenu, Product, Order, CourierProduct, Review)
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin

class StoreMenuInLine(admin.TabularInline, TranslationInlineModelAdmin):
    model = StoreMenu
    extra = 1

@admin.register(Store)
class StoreAdmin(TranslationAdmin):
    inlines = [StoreMenuInLine]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(UserProfile, Category, Contact, Address,
                     Product, Order, CourierProduct, Review)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }




