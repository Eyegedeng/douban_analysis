<template>
  <div>
    <h3>导演上榜次数 Top 10</h3>
    <div ref="chartRef" style="height:400px"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({ data: Array })
const chartRef = ref(null)
let chart = null

function draw() {
  if (!chart || !props.data) return
  const names = props.data.map(d => d.director)
  const values = props.data.map(d => d.cnt)
  chart.setOption({
    tooltip: { trigger: 'axis', backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    xAxis: { data: names, axisLabel: { rotate: 45, color: '#999', fontSize: 11 }, axisTick: { show: false } },
    yAxis: { name: '上榜次数', nameTextStyle: { color: '#999', fontSize: 11 }, min: 0, max: 10, axisLabel: { color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
    series: [{
      type: 'bar',
      data: values,
      itemStyle: { color: '#66b3ff' },
      barWidth: '50%',
    }],
    grid: { left: 45, right: 20, top: 30, bottom: 80 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
