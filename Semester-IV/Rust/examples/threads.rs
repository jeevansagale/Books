// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let total = Arc::new(Mutex::new(0_u32));
    let mut workers = Vec::new();

    for _ in 0..4 {
        let total_for_worker = Arc::clone(&total);
        workers.push(thread::spawn(move || {
            let mut value = total_for_worker
                .lock()
                .expect("counter mutex was poisoned");
            *value += 1;
        }));
    }

    for worker in workers {
        worker.join().expect("worker thread panicked");
    }

    println!("total={}", *total.lock().expect("counter mutex was poisoned"));
}
