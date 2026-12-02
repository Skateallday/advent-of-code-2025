function filterGifts(gifts) {
  // Code here
  for (let i = 0; i<gifts.length; i++ ){
    if (gifts[i].includes("#")){
      gifts.splice(i, 1)
    }
  }
  console.log(gifts)
  return gifts
}
