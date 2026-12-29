use crawlora_hltb::{Client, HltbFiltersParams, ModelHltbFilterCatalog};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.hltb.filters(Default::default()).await?;
    let data: ModelHltbFilterCatalog = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
