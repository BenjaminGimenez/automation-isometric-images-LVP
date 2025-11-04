import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Paths:
    OUTPUT_DIR: str = os.getenv("OUTPUT_DIR", "/data/liverpool/isometricas")
    FAILED_DIR: str = os.getenv("FAILED_DIR", "/data/liverpool/isometricas/failed")
    LOGS_DIR: str = os.getenv("LOGS_DIR", "/data/liverpool/logs")
    TMP_DIR: str = os.getenv("TMP_DIR", "/tmp/isom")

@dataclass
class AthenaCfg:
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    DATABASE: str = os.getenv("ATHENA_DATABASE", "datalake_raw")
    OUTPUT_BUCKET: str = os.getenv("ATHENA_OUTPUT_BUCKET", "")
    WORKGROUP: str = os.getenv("ATHENA_WORKGROUP", "primary")

@dataclass
class OpenAICfg:
    API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

@dataclass
class ClaidCfg:
    API_KEY: str = os.getenv("CLAID_API_KEY", "")
    ENDPOINT: str = os.getenv("CLAID_ENDPOINT", "https://api.claid.ai")

@dataclass
class RuntimeCfg:
    MAX_WORKERS: int = int(os.getenv("MAX_WORKERS", "6"))

@dataclass
class AppCfg:
    paths: Paths = Paths()
    athena: AthenaCfg = AthenaCfg()
    openai: OpenAICfg = OpenAICfg()
    claid: ClaidCfg = ClaidCfg()
    runtime: RuntimeCfg = RuntimeCfg()

def ensure_dirs(cfg: AppCfg) -> None:
    for p in [cfg.paths.OUTPUT_DIR, cfg.paths.FAILED_DIR, cfg.paths.LOGS_DIR, cfg.paths.TMP_DIR]:
        os.makedirs(p, exist_ok=True)