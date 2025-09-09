class Config:
    def __init__(self):
        self.max_length_cot = 256
        self.max_length_direct = 32
        self.limit_dataset_size = 0
        self.api_time_interval = 2.0
        self.temperature = 0.3
        self.dataset = 'format_txt'
        self.api_key = "YOUR_API_KEY_HERE"
        self.SC = False

    def __getattr__(self, name):
        raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")


args = Config()
