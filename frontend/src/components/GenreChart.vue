<template>
  <div>
    <h3>电影类型分布</h3>
    <div ref="chartRef" style="height:500px"></div>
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
  const names = props.data.map(d => d.name)
  const values = props.data.map(d => d.cnt)
  chart.setOption({
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    xAxis: { name: '上榜次数', nameLocation: 'end', nameGap: 25, nameTextStyle: { color: '#999', fontSize: 11 }, axisLabel: { color: '#999', fontSize: 11 }, splitLine: { lineStyle: { color: '#f0f0f0' } } },
    yAxis: { name: '类型', data: names, type: 'category', axisLabel: { color: '#666', fontSize: 12 } },
    series: [{
      type: 'bar',
      data: values,
      itemStyle: { color: '#8dc149' },
      label: { show: true, position: 'right', fontSize: 10 },
    }],
    grid: { left: 100, right: 90, top: 10, bottom: 30 },
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
