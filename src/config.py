"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Safe operating limits for the paper-trading agent."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    alpaca_api_key: str = ""
    alpaca_api_secret: str = ""
    alpaca_paper: bool = True
    symbol: str = "SPY"
    max_risk_per_trade_pct: float = 0.005
    max_daily_loss_pct: float = 0.02
    max_open_positions: int = 1

    def credentials_are_configured(self) -> bool:
        return bool(self.alpaca_api_key and self.alpaca_api_secret)
