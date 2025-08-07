import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage



class TestFeedPage:


    @allure.title('Проверка увеличения счетчика "Выполнено за всё время" при создании нового заказа')
    def test_change_of_quantity_of_orders(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_feed_button_in_header()
        orders_count_1 = feed_page.get_quantity_of_orders()
        main_page.click_constructor_button()
        main_page.click_login_button_on_main()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_make_order_button()
        main_page.main_page_loading_wait()
        main_page.click_close_button_of_conformation()
        main_page.click_feed_button_in_header()
        main_page.main_page_loading_wait()
        orders_count_2 = feed_page.get_quantity_of_orders()
        assert orders_count_1 < orders_count_2


    @allure.title('Проверка увеличения счетчика "Выполнено за сегодня" при создании нового заказа')
    def test_change_of_quantity_of_daily_orders(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_feed_button_in_header()
        orders_count_1 = feed_page.get_quantity_of_orders_daily()
        main_page.click_constructor_button()
        main_page.click_login_button_on_main()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_make_order_button()
        main_page.main_page_loading_wait()
        main_page.click_close_button_of_conformation()
        main_page.click_feed_button_in_header()
        main_page.main_page_loading_wait()
        orders_count_2 = feed_page.get_quantity_of_orders_daily()
        assert orders_count_1 < orders_count_2


    @allure.title('Проверка появления номера заказа в разделе "В работе" после оформления заказа')
    def test_displaying_new_order_in_progress_feed_success(self, driver, set_user_tokens):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_login_button_on_main()
        main_page.drag_and_drop_ingredient_to_order()
        main_page.click_make_order_button()
        main_page.main_page_loading_wait()
        new_order_id = main_page.get_number_of_order_in_conformation()
        main_page.click_close_button_of_conformation()
        main_page.click_feed_button_in_header()
        main_page.main_page_loading_wait()
        assert feed_page.get_order_number_in_feed_progress_section() == '0' + new_order_id
