<template>
  <div>
    <h3>评分区间分布</h3>
    <div ref="chartRef" style="height:400px"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({ data: Object })
const chartRef = ref(null)
let chart = null

function draw() {
  if (!chart || !props.data) return
  chart.setOption({
    tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)', backgroundColor: '#fff', borderColor: '#eee', textStyle: { color: '#333', fontSize: 12 } },
    legend: { bottom: 0, textStyle: { color: '#999', fontSize: 11 } },
    series: [{
      type: 'pie',
      radius: ['35%', '65%'],
      center: ['50%', '45%'],
      startAngle: -45,
      label: { formatter: '{b}\n{d}%' },
      data: [
        { value: props.data.lt90, name: '< 9.0分', itemStyle: { color: '#66b3ff' } },
        { value: props.data.r90_93, name: '9.0分-9.3分', itemStyle: { color: '#99ff99' } },
        { value: props.data.r93_95, name: '9.3分-9.5分', itemStyle: { color: '#ffcc99' } },
        { value: props.data.gt95, name: '9.5分+', itemStyle: { color: '#ff9999' } },
      ],
    }],
  })
}

onMounted(() => { chart = echarts.init(chartRef.value); draw() })
onUnmounted(() => chart?.dispose())
watch(() => props.data, draw)
</script>
