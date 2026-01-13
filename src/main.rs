use macroquad::prelude::*;

#[macroquad::main("Tron")]
async fn main() {
    loop {
        clear_background(BLACK);

        draw_text("Tron Game", 20.0, 40.0, 30.0, GREEN);

        next_frame().await;
    }
}
