FROM rust:latest

WORKDIR /app

# Copy the entire project
COPY . .

# Build the project
RUN cargo build --release

# The binary will be at ./target/release/tron
CMD ["./target/release/tron"]
