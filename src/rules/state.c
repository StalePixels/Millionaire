/* The state of the game, in main memory: the rules change it and the screens show it. */
#include "rules.h"

game_t g;
uint16_t seed;
uint8_t news[NEWS_MOST], news_n;
int32_t news_tax;
int32_t offers[6];
int32_t selling_price;
int16_t score;
int32_t played, played_half, played_whole;
uint8_t quality[4];
