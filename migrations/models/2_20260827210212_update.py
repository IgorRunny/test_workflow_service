from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "block" ALTER COLUMN "operation" TYPE VARCHAR(16) USING "operation"::VARCHAR(16);
        COMMENT ON COLUMN "block"."operation" IS NULL;
        ALTER TABLE "workflow_block_run" ALTER COLUMN "operation" TYPE VARCHAR(16) USING "operation"::VARCHAR(16);
        COMMENT ON COLUMN "workflow_block_run"."operation" IS NULL;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "block" ALTER COLUMN "operation" TYPE VARCHAR(16) USING "operation"::VARCHAR(16);
        COMMENT ON COLUMN "block"."operation" IS 'ADD: add\nSUB: sub\nMUL: mul\nDIV: div\nPOW: pow\nROOT: root\nROUND: round';
        ALTER TABLE "workflow_block_run" ALTER COLUMN "operation" TYPE VARCHAR(16) USING "operation"::VARCHAR(16);
        COMMENT ON COLUMN "workflow_block_run"."operation" IS 'ADD: add\nSUB: sub\nMUL: mul\nDIV: div\nPOW: pow\nROOT: root\nROUND: round';"""


MODELS_STATE = (
    "eJztm1tz2jgUgP+Kx0/ZmWynoWnayRsBp2VLTAacbaeX8QhbEA9GdmW5JNPNf19Jvl8ghn"
    "KxiZ5CjnRk+ZN0dM6R/FueOya0vVdtiC3jXr6UfssIzCH9kSs5lWTguomcCQgY27wqSOqM"
    "PYKBQah0AmwPUpEJPQNbLrEcRKXIt20mdAxa0ULTROQj66cPdeJMIbmHmBZ8+0HFFjLhA/"
    "Sif92ZPrGgbWa6apns2Vyuk0eXy3qIXPOK7Glj3XBsf46Syu4juXdQXNtChEmnEEEMCGTN"
    "E+yz7rPehe8ZvVHQ06RK0MWUjgknwLdJ6nXHeiKTdV0daPpI0XRdXgOQ4SAGl3bV428/ZV"
    "34u3V2/u78/ZuL8/e0Cu9mLHn3FDw6ARMocjyqJj/xckBAUIMzTqD+gthjXSqQ7dwDXI42"
    "pZLjSzue5xvRXAU4EiSEk1m1D8Rz8KDbEE0JWxqtt29XAP23Pex8bA9PaK2/2CMdugyC1a"
    "GGRa2gjFFPKLNFtQbhsPoR0j17/boCXVprKV1elqVLn0hgsLSzhP8ZDdRywimVHGXTMoj0"
    "n2RbXsFWNID2CrgMBmt57nk/7TTTk5v2lzzuTn9wxeE4Hpli3gpv4IqiZwZ6MktZEyYYA2"
    "O2ANjUCyVOy1lWt1g0b83zEoDAlINkb8zeL9yyrmzHmJXtZUHByq1sHFcRO9mx7GQGhoyE"
    "DkoMQZeWEGsOlxiDjGbeHoSqr6IfDbQKMn1Bc4Dsx3DIV3DWejfKSGvf3GZMRbetKaykxa"
    "WPOenJRc58xI1In3vaR4n9K30dqEreosT1tK8y6xPwiaMjZ6EDMzU7I2lELWP7fdfccNSz"
    "mmLU6zLqEaPUsIe9T0ad/13DoYrqH6FHtRN/1XEZkDXjgozSEZI+u6jiuuZXRcpzvchjdg"
    "GmvwjERczXtgOWOAQZrRznCVNrIOkVZLuDu6u+It0OlU5v1At92NgY8UImogKLcAZDpd1f"
    "z01NRmTh4BlluNA9Al2vOCxXof71pyG0l0320A/9HLY1ok01d0gSaZkh5o60jn20JVbcdx"
    "/6qAKv0DuoPa5dxkARNrkkDIrLTldFQot0LREM7W1nEcGQcItFMCRGXQRDtQyGNnIehc9Y"
    "yWfcnrdYzVFsDKR9eIp8Yq3wFqOJ97zHyEOk7buN3zIuKTWVFm/lh3AnhTtZx9XcUMdCuJ"
    "MvcdSruJOxya1uRtMqzxvTJgzvVuxpPk221taUVhFMS5jGfshaWHNagmxIthDwFEGXHFI4"
    "GFpT9Ak+ctg92iuAjLLgsiQn2TDIy7x2KsZgETui+QlGGdA3h8HJRKc96rS7ily0DVtgG1"
    "97OVKwaYNYTvUw95AKRxcroqv08UaFCCs+XdlFmBU2KyKsPe5eIsJ6Ob62iLBe4qiLCOsw"
    "0YCFXJ/ov4Dtl5yFrLhMk9Pb8DpNPe8ibPM2TeZ2mE82g51XFLQr0KZ+P/FLDkzYAZ+C/H"
    "khPMggT7T3d9wnuxCZjNh6wOVbRe321A+XUqj/HQ3vVJVLqLOKuKQzuLntK5rSvZQMZ+6y"
    "GMD8jq7bvT4TTYBlw2DeHfxyH8TYKbnYp8GHJasjVthopJqzKDTli5bZqQsfosRLpD9QP0"
    "TV81+niBur4sZqPSf4Nqz+ITLGNTMh23YR6R6yHtBEQbjcz6eJw3zSljLEx3W14zSXy0xm"
    "Vv3ywzWzAn+cHqYdkNS7fv/Q+eFnUsPVs8I7yQeL5K9I/tbRojY0DSiSvy9x1Kskfw+bqK"
    "zbQO84ijJ8jCHaBHdBUwAXyUqRrBTJym0kK8XVNXF1rYYhdKWra1U+hDrgV+FNYb+Dj32e"
    "/gdoQ1Kh"
)
