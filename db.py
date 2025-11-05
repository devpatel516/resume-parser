import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SSL_CA_PATH = os.path.join(BASE_DIR, "isrgrootx1.pem")

# PyMySQL does not support `ssl_mode` in the URL. Pass TLS options via
# connect_args instead.
DATABASE_URL = (
    "mysql+pymysql://3SugnHuZFbuet4r.root:rIuydbWUwb4KY5zU@"
    "gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl_ca": SSL_CA_PATH,
        "ssl_verify_cert": True,
        "ssl_verify_identity": True,
    },
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
